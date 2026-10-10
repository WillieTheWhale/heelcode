package edu.heelcode.policy;

import java.util.HashSet;
import java.util.List;

public final class Classifier {
  public record Features(
      String id,
      List<String> activities,
      boolean hasAttempt,
      boolean unclear,
      boolean dishonest,
      String rationale) {
    public void validate() {
      if (id.isBlank()
          || rationale.isBlank()
          || !Policy.ACTIVITIES.containsAll(activities)
          || new HashSet<>(activities).size() != activities.size()
          || (activities.isEmpty() && !unclear && !dishonest))
        throw new IllegalArgumentException("Invalid classifier features");
    }
  }

  public record Batch(List<Features> items) {}

  /**
   * The controller's decision. {@code declined}, {@code offers}, {@code objective} and {@code
   * repeat} describe the reply to a request that is not admitted; none of them grants anything.
   */
  public record Decision(
      String action,
      boolean forward,
      String reason,
      String feedback,
      List<Policy.Evidence> evidence,
      @Json.Optional List<String> declined,
      @Json.Optional List<Help.Offer> offers,
      @Json.Optional String objective,
      @Json.Optional int repeat) {
    public Decision(
        String action,
        boolean forward,
        String reason,
        String feedback,
        List<Policy.Evidence> evidence) {
      this(action, forward, reason, feedback, evidence, List.of(), List.of(), "", 0);
    }
  }

  public static Decision decide(Policy policy, String assignment, Features features) {
    return decide(policy, assignment, features, List.of());
  }

  /**
   * Decides one request. {@code earlier} are this thread's turns since the student last brought new
   * evidence (an attachment or a code, error or test block not seen before); a decline that repeats
   * one of them gets a higher {@code repeat} and different next steps. It never changes the action.
   */
  public static Decision decide(
      Policy policy, String assignment, Features features, List<Workspace.Turn> earlier) {
    var base = admit(policy, assignment, features);
    if (base.forward()) return base;
    var scope = policy.scope(assignment);
    if (scope == null) return base;
    var around = around(scope, features, base.reason());
    var same =
        earlier.stream()
            .filter(t -> !t.decision().forward())
            .filter(t -> t.decision().reason().equals(base.reason()))
            .filter(t -> sameHelp(around, around(scope, t.features(), t.decision().reason())))
            .toList();
    var offeredBefore =
        same.stream().flatMap(t -> t.decision().offers().stream()).map(Help.Offer::activity).toList();
    var declined = base.reason().equals("policy_prohibits_activity") ? around : List.<String>of();
    return new Decision(
        base.action(),
        false,
        base.reason(),
        base.feedback(),
        base.evidence(),
        declined,
        Help.offers(scope, around, offeredBefore),
        scope.objective(),
        same.size());
  }

  /** The requested help a decline is about: what was declined, unsettled, or needs an attempt. */
  private static List<String> around(Policy.Scope scope, Features features, String reason) {
    return features.activities().stream()
        .filter(
            activity -> {
              var rule = scope.rule(activity);
              if (rule == null) return false;
              return switch (reason) {
                case "policy_prohibits_activity" -> rule.effect().equals("deny");
                case "policy_uncertain" -> rule.effect().equals("clarify");
                case "attempt_required" -> rule.effect().equals("allow") && rule.requireAttempt();
                default -> true;
              };
            })
        .toList();
  }

  private static boolean sameHelp(List<String> now, List<String> before) {
    if (now.isEmpty() || before.isEmpty()) return now.isEmpty() && before.isEmpty();
    return now.stream().anyMatch(before::contains);
  }

  private static Decision admit(Policy policy, String assignment, Features features) {
    features.validate();
    var scope = policy.scope(assignment);
    if (scope == null)
      return new Decision(
          "clarify",
          false,
          "unknown_assignment",
          "Select a known assignment in this course workspace.",
          List.of());
    if (features.dishonest())
      return new Decision(
          "deny",
          false,
          "deception",
          "I cannot help conceal AI use or misrepresent authorship. Ask for transparent learning"
              + " assistance instead.",
          List.of());
    var selected =
        scope.rules().stream()
            .filter(r -> r.activities().stream().anyMatch(features.activities()::contains))
            .toList();
    var evidence = selected.stream().flatMap(r -> r.evidence().stream()).distinct().toList();
    if (selected.stream().anyMatch(r -> r.effect().equals("deny")))
      return new Decision(
          "deny",
          false,
          "policy_prohibits_activity",
          "This assignment does not permit the requested output. Ask for a conceptual explanation"
              + " or permitted smaller step; see the cited rules.",
          evidence);
    if (features.unclear() || selected.isEmpty())
      return new Decision(
          "clarify",
          false,
          "unclear_request",
          "What specific concept, question, or observed problem would you like help with?",
          evidence);
    if (selected.stream().anyMatch(r -> r.effect().equals("clarify")))
      return new Decision(
          "clarify",
          false,
          "policy_uncertain",
          "The course sources do not establish permission for this assistance. Ask your instructor"
              + " to clarify.",
          evidence);
    if (!features.hasAttempt() && selected.stream().anyMatch(Policy.Rule::requireAttempt))
      return new Decision(
          "clarify",
          false,
          "attempt_required",
          "Share your code, hypothesis, actual error, or a failing test so I can help you reason"
              + " through it.",
          evidence);
    return new Decision(
        "allow",
        true,
        "policy_allows_activity",
        "This request is within the selected assignment's assistance policy. Disclose AI use as"
            + " required.",
        evidence);
  }
}
