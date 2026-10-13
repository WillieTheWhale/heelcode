package edu.heelcode.policy;

import java.util.HashSet;
import java.util.List;
import java.util.Set;

public record Policy(String courseId, String version, List<Scope> scopes) {
  public static final List<String> ACTIVITIES =
      List.of(
          "concept",
          "hint",
          "debug",
          "test_design",
          "test_code",
          "pseudocode",
          "implementation",
          "full_solution",
          "writeup",
          "logistics");

  public record Evidence(String source, String quote) {}

  public record Rule(
      List<String> activities, String effect, boolean requireAttempt, List<Evidence> evidence) {}

  /**
   * Objective evidence with this source is the instructor's own wording, entered in review. Only a
   * reviewed policy may carry it; a generated draft must cite the course documents.
   */
  public static final String INSTRUCTOR = "instructor";

  /**
   * One assignment (or the '*' course baseline). {@code objective} names the work students must do
   * themselves; it is the reason given when a request is declined, never a permission.
   */
  public record Scope(
      String id,
      String title,
      List<Rule> rules,
      @Json.Optional String objective,
      @Json.Optional List<Evidence> objectiveEvidence) {
    public Scope(String id, String title, List<Rule> rules) {
      this(id, title, rules, "", List.of());
    }

    /** The rule that covers an activity, or null when none does. */
    public Rule rule(String activity) {
      return rules.stream().filter(r -> r.activities().contains(activity)).findFirst().orElse(null);
    }

    public Scope withObjective(String text, List<Evidence> evidence) {
      return new Scope(id, title, rules, text, evidence);
    }
  }

  public void validate(Course course) {
    if (!courseId.equals(course.courseId()) || version.isBlank() || scopes.isEmpty())
      throw new IllegalArgumentException("Policy identity is missing or does not match course");
    var ids = new HashSet<String>();
    for (var scope : scopes) {
      if (!scope.id().matches("\\*|[A-Za-z0-9_-]{1,80}")
          || !ids.add(scope.id())
          || scope.title().isBlank())
        throw new IllegalArgumentException("Invalid or duplicated scope");
      var seen = new HashSet<String>();
      for (var rule : scope.rules()) {
        if (!Set.of("allow", "deny", "clarify").contains(rule.effect())
            || rule.activities().isEmpty())
          throw new IllegalArgumentException("Invalid policy rule");
        for (var activity : rule.activities()) {
          if (!ACTIVITIES.contains(activity) || !seen.add(activity))
            throw new IllegalArgumentException("Unknown or duplicated activity: " + activity);
        }
        if (rule.evidence().isEmpty())
          throw new IllegalArgumentException("Every rule needs source evidence");
        for (var evidence : rule.evidence()) {
          var source =
              course.sources().stream()
                  .filter(s -> s.id().equals(evidence.source()))
                  .findFirst()
                  .orElseThrow(
                      () ->
                          new IllegalArgumentException(
                              "Unknown cited source: " + evidence.source()));
          if (evidence.quote().length() < 12 || !source.text().contains(evidence.quote()))
            throw new IllegalArgumentException(
                "Citation is not a verbatim source passage: " + evidence.source());
        }
      }
      if (!seen.equals(new HashSet<>(ACTIVITIES)))
        throw new IllegalArgumentException("Incomplete scope: " + scope.id());
      validateObjective(scope, course);
    }
    if (!ids.contains("*"))
      throw new IllegalArgumentException("Course baseline scope '*' is required");
  }

  /** Rejects a generated draft that claims instructor-written evidence. */
  public void requireGenerated() {
    for (var scope : scopes)
      if (scope.objectiveEvidence().stream().anyMatch(e -> e.source().equals(INSTRUCTOR)))
        throw new IllegalArgumentException(
            "A generated objective must cite the course documents: " + scope.id());
  }

  private static void validateObjective(Scope scope, Course course) {
    var text = scope.objective().strip();
    if (!text.equals(scope.objective()) || text.length() > 400)
      throw new IllegalArgumentException("Objective must be trimmed and at most 400 characters");
    if (text.isEmpty()) {
      if (!scope.objectiveEvidence().isEmpty())
        throw new IllegalArgumentException("Objective evidence without an objective: " + scope.id());
      return;
    }
    if (scope.objectiveEvidence().isEmpty())
      throw new IllegalArgumentException("Every objective needs evidence: " + scope.id());
    for (var evidence : scope.objectiveEvidence()) {
      if (evidence.source().equals(INSTRUCTOR)) {
        if (!evidence.quote().equals(text))
          throw new IllegalArgumentException("Instructor evidence must quote the objective itself");
        continue;
      }
      var source =
          course.sources().stream().filter(s -> s.id().equals(evidence.source())).findFirst();
      if (source.isEmpty()
          || evidence.quote().length() < 12
          || !source.get().text().contains(evidence.quote()))
        throw new IllegalArgumentException(
            "Objective citation is not a verbatim source passage: " + evidence.source());
    }
  }

  public Scope scope(String id) {
    return scopes.stream().filter(s -> s.id().equals(id)).findFirst().orElse(null);
  }
}
