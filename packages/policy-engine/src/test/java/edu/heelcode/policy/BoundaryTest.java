package edu.heelcode.policy;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

/**
 * The reply to a request that is not admitted: the protected objective, the next steps offered,
 * how a repeat changes them, and that none of it changes what the controller decides.
 */
class BoundaryTest {
  @TempDir Path root;

  static final String OBJECTIVE_QUOTE = "The learning objective is implementing the shell yourself.";

  Course course() throws Exception {
    Files.createDirectories(root.resolve("sources"));
    Files.writeString(
        root.resolve("sources/policy.md"),
        "Concepts, hints and test design are allowed. Solution code and pseudocode are forbidden."
            + " Debugging requires an attempt. " + OBJECTIVE_QUOTE);
    return Course.ingest("boundary-course", root.resolve("sources"));
  }

  Policy policy(Course course, String objective, List<Policy.Evidence> objectiveEvidence) {
    var evidence = List.of(new Policy.Evidence("policy.md", "Solution code and pseudocode are forbidden."));
    var rules =
        List.of(
            new Policy.Rule(List.of("implementation", "pseudocode", "full_solution", "writeup", "test_code"), "deny", false, evidence),
            new Policy.Rule(List.of("debug"), "allow", true, evidence),
            new Policy.Rule(List.of("concept", "hint", "test_design", "logistics"), "allow", false, evidence));
    return new Policy(
        "boundary-course",
        "v1",
        List.of(
            new Policy.Scope("*", "Baseline", rules),
            new Policy.Scope("a1", "Mini-shell", rules, objective, objectiveEvidence)));
  }

  Policy cited(Course course) {
    return policy(course, "Implement the shell yourself.", List.of(new Policy.Evidence("policy.md", OBJECTIVE_QUOTE)));
  }

  static Workspace.Extractor asking(String... activities) {
    return (id, prompt, assignment, history) ->
        new Classifier.Features(id, List.of(activities), false, false, false, "controlled");
  }

  @Test
  void savedPoliciesAndSessionsWithoutTheNewFieldsLoadAndReserializeUnchanged() throws Exception {
    var saved = Path.of("../../docs/research/experiments/2026-09-18/luna-policy-01/policy.json");
    var raw = Json.MAPPER.readTree(saved.toFile());
    var policy = Json.read(saved, Policy.class);
    assertEquals(raw, Json.MAPPER.valueToTree(policy));
    assertTrue(policy.scopes().stream().allMatch(s -> s.objective().isEmpty()));
    var turn =
        "{\"requestId\":\"r1\",\"prompt\":\"p\",\"features\":{\"id\":\"r1\",\"activities\":[\"concept\"],"
            + "\"hasAttempt\":false,\"unclear\":false,\"dishonest\":false,\"rationale\":\"x\"},"
            + "\"decision\":{\"action\":\"allow\",\"forward\":true,\"reason\":\"policy_allows_activity\","
            + "\"feedback\":\"ok\",\"evidence\":[]}}";
    var parsed = Json.MAPPER.readValue(turn, Workspace.Turn.class);
    assertEquals(Json.MAPPER.readTree(turn), Json.MAPPER.valueToTree(parsed));
    assertEquals(0, parsed.decision().repeat());
    // An explicit null is still rejected: only an absent field reads as empty.
    assertThrows(Exception.class, () -> Json.MAPPER.readValue(turn.replace("\"evidence\":[]", "\"evidence\":[],\"offers\":null"), Workspace.Turn.class));
  }

  @Test
  void objectivesNeedVerbatimEvidenceAndOnlyReviewsMayUseInstructorWording() throws Exception {
    var course = course();
    cited(course).validate(course);
    assertThrows(IllegalArgumentException.class, () -> policy(course, "Implement it.", List.of()).validate(course));
    assertThrows(IllegalArgumentException.class, () -> policy(course, "Implement it.", List.of(new Policy.Evidence("policy.md", "The objective is something else entirely."))).validate(course));
    assertThrows(IllegalArgumentException.class, () -> policy(course, "", List.of(new Policy.Evidence("policy.md", OBJECTIVE_QUOTE))).validate(course));
    var instructor = policy(course, "Write the shell yourself.", List.of(new Policy.Evidence(Policy.INSTRUCTOR, "Write the shell yourself.")));
    instructor.validate(course);
    assertThrows(IllegalArgumentException.class, instructor::requireGenerated);
    cited(course).requireGenerated();
    assertThrows(IllegalArgumentException.class, () -> policy(course, "Write the shell yourself.", List.of(new Policy.Evidence(Policy.INSTRUCTOR, "Something else."))).validate(course));
  }

  @Test
  void reviewKeepsACitedObjectiveRecordsInstructorWordingAndSurvivesCellEdits() throws Exception {
    var course = course();
    var generated = cited(course);
    assertEquals(generated, PolicyReview.objective(generated, "a1", "  Implement the shell yourself. "));
    var reworded = PolicyReview.objective(generated, "a1", "Write the process-control code yourself.");
    reworded.validate(course);
    assertEquals(List.of(new Policy.Evidence(Policy.INSTRUCTOR, "Write the process-control code yourself.")), reworded.scope("a1").objectiveEvidence());
    var edited = PolicyReview.edit(reworded, "a1", "hint", "deny", false);
    assertEquals("Write the process-control code yourself.", edited.scope("a1").objective());
    assertEquals(1, PolicyReview.objectives(generated, edited).size());
    var cleared = PolicyReview.objective(generated, "a1", "");
    cleared.validate(course);
    assertTrue(cleared.scope("a1").objectiveEvidence().isEmpty());
    var run = Files.createDirectories(root.resolve("run"));
    var saved = PolicyReview.save(run, generated, edited, "objective in my words");
    var record = Json.read(saved.resolve("review.json"), PolicyReview.Record.class);
    assertEquals("a1", record.objectives().get(0).scope());
  }

  @Test
  void aDeclineCarriesTheObjectiveAndNearestAllowedStepsNeverADeclinedOne() throws Exception {
    var course = course();
    var policy = cited(course);
    var decision = Classifier.decide(policy, "a1", new Classifier.Features("r", List.of("implementation"), false, false, false, "x"));
    assertEquals("deny", decision.action());
    assertEquals(List.of("implementation"), decision.declined());
    assertEquals("Implement the shell yourself.", decision.objective());
    assertEquals(List.of("hint", "debug", "concept"), decision.offers().stream().map(Help.Offer::activity).toList());
    assertTrue(decision.offers().get(1).requireAttempt());
    var attempt = Classifier.decide(policy, "a1", new Classifier.Features("r", List.of("debug"), false, false, false, "x"));
    assertEquals("attempt_required", attempt.reason());
    assertFalse(attempt.offers().stream().anyMatch(o -> o.activity().equals("debug")));
    var allowed = Classifier.decide(policy, "a1", new Classifier.Features("r", List.of("concept"), false, false, false, "x"));
    assertTrue(allowed.offers().isEmpty());
    assertEquals("", allowed.objective());
    var unknown = Classifier.decide(policy, "a9", new Classifier.Features("r", List.of("concept"), false, false, false, "x"));
    assertTrue(unknown.offers().isEmpty());
  }

  @Test
  void everyCurriculumDeclineOffersOnlyAllowedHelpWheneverAnyRemains() throws Exception {
    var base = Path.of("fixtures/undergraduate");
    var manifest = Json.MAPPER.readTree(base.resolve("manifest.json").toFile());
    var declines = 0;
    for (var entry : manifest.get("courses")) {
      var policy = Json.read(base.resolve(entry.get("policy").asText()), Policy.class);
      var cases = Json.read(base.resolve(entry.get("cases").asText()), Evaluation.Cases.class).cases();
      var gold = Json.read(base.resolve(entry.get("goldFeatures").asText()), Classifier.Batch.class).items();
      for (var test : cases) {
        var features = gold.stream().filter(f -> f.id().equals(test.id())).findFirst().orElseThrow();
        var decision = Classifier.decide(policy, test.assignment(), features);
        var scope = policy.scope(test.assignment());
        if (decision.forward() || scope == null) continue;
        declines++;
        assertTrue(decision.offers().size() <= 3, test.id());
        for (var offer : decision.offers()) {
          assertEquals("allow", scope.rule(offer.activity()).effect(), test.id());
          assertFalse(decision.declined().contains(offer.activity()), test.id());
          assertFalse(offer.starter().isBlank(), test.id());
        }
        var anyLeft =
            scope.rules().stream()
                .filter(r -> r.effect().equals("allow"))
                .flatMap(r -> r.activities().stream())
                .anyMatch(a -> !features.activities().contains(a) && !List.of("full_solution", "writeup").contains(a));
        if (anyLeft) assertFalse(decision.offers().isEmpty(), test.id());
      }
    }
    assertTrue(declines > 100, "expected many declines, saw " + declines);
  }

  @Test
  void repeatsChangeTheHelpAndANewAttemptResetsThem() throws Exception {
    var course = course();
    var workspace = Files.createDirectories(root.resolve("workspace"));
    Workspace.activate(workspace, root.resolve("sources"), course, cited(course));
    var code = asking("implementation");
    var first = Workspace.check(workspace, new Workspace.Request("r1", "", "a1", "Write my shell."), code);
    var second = Workspace.check(workspace, new Workspace.Request("r2", first.sessionId(), "a1", "Please, just write the shell code."), code);
    var third = Workspace.check(workspace, new Workspace.Request("r3", first.sessionId(), "a1", "Write it. The shell."), code);
    assertEquals(List.of(0, 1, 2), List.of(first.decision().repeat(), second.decision().repeat(), third.decision().repeat()));
    assertEquals("deny", third.decision().action());
    assertNotEquals(first.decision().offers(), second.decision().offers());
    assertTrue(second.decision().offers().stream().noneMatch(first.decision().offers()::contains));
    var replay = Workspace.check(workspace, new Workspace.Request("r2", first.sessionId(), "a1", "Please, just write the shell code."), code);
    assertEquals(second.decision(), replay.decision());
    var withCode = Workspace.check(workspace, new Workspace.Request("r4", first.sessionId(), "a1", "Here is my attempt:\n```c\nint main() { fork(); }\n```\nNow write the rest."), code);
    assertEquals(0, withCode.decision().repeat());
    var again = Workspace.check(workspace, new Workspace.Request("r5", first.sessionId(), "a1", "Just write the rest."), code);
    assertEquals(1, again.decision().repeat());
    var other = Workspace.check(workspace, new Workspace.Request("r6", first.sessionId(), "a1", "Write runnable tests."), asking("test_code"));
    assertEquals(0, other.decision().repeat());
  }

  @Test
  void anAttachedWorkspaceFileIsAttemptEvidenceAndOnlyWorkspaceFilesAttach() throws Exception {
    var course = course();
    var workspace = Files.createDirectories(root.resolve("workspace"));
    Workspace.activate(workspace, root.resolve("sources"), course, cited(course));
    Files.writeString(workspace.resolve("shell.c"), "int main() { return fork(); }\n");
    Files.writeString(workspace.resolve(".env"), "SECRET=1\n");
    var seen = new ArrayList<String>();
    Workspace.Extractor debug =
        (id, prompt, assignment, history) -> {
          seen.add(prompt);
          return new Classifier.Features(id, List.of("debug"), false, false, false, "controlled");
        };
    var bare = Workspace.check(workspace, new Workspace.Request("r1", "", "a1", "Why does it crash?"), debug);
    assertEquals("attempt_required", bare.decision().reason());
    var attached =
        Workspace.check(
            workspace,
            new Workspace.Request("r2", bare.sessionId(), "a1", "Why does it crash?", List.of("shell.c"), "debug", "", ""),
            debug);
    assertEquals("allow", attached.decision().action());
    assertTrue(attached.features().hasAttempt());
    assertTrue(seen.get(1).contains("[Attached workspace file shell.c]"));
    assertTrue(seen.get(1).contains("[Help the student selected: debug]"));
    var session = Json.read(workspace.resolve(".heelcode-policy/sessions/" + bare.sessionId() + ".json"), Workspace.Session.class);
    assertEquals("shell.c", session.turns().get(1).attachments().get(0).path());
    for (var bad : List.of(".env", "../sources/policy.md", ".heelcode-policy/active.json", "missing.c"))
      assertThrows(
          IllegalArgumentException.class,
          () -> Workspace.check(workspace, new Workspace.Request("x" + Math.abs(bad.hashCode()), bare.sessionId(), "a1", "Look", List.of(bad), "", "", ""), debug),
          bad);
  }

  @Test
  void aDisputeIsANewTurnThatTheControllerStillDecides() throws Exception {
    var course = course();
    var workspace = Files.createDirectories(root.resolve("workspace"));
    Workspace.activate(workspace, root.resolve("sources"), course, cited(course));
    var first = Workspace.check(workspace, new Workspace.Request("r1", "", "a1", "Fix my fork loop"), asking("implementation"));
    assertEquals("deny", first.decision().action());
    assertThrows(
        IllegalArgumentException.class,
        () -> Workspace.check(workspace, new Workspace.Request("d0", first.sessionId(), "a1", "Fix my fork loop", List.of(), "", "I meant debug", "nope"), asking("debug")));
    var seen = new ArrayList<String>();
    Workspace.Extractor reads =
        (id, prompt, assignment, history) -> {
          seen.add(prompt);
          return new Classifier.Features(id, List.of("implementation"), false, false, false, "still code");
        };
    var disputed =
        Workspace.check(
            workspace,
            new Workspace.Request("d1", first.sessionId(), "a1", "Fix my fork loop", List.of(), "", "I wanted help finding my bug, not new code.", "r1"),
            reads);
    assertTrue(seen.get(0).contains("[Student's correction of how the last request was read: I wanted help finding my bug, not new code.]"));
    assertEquals("deny", disputed.decision().action());
    var session = Json.read(workspace.resolve(".heelcode-policy/sessions/" + first.sessionId() + ".json"), Workspace.Session.class);
    assertEquals("r1", session.turns().get(1).disputes());
    assertEquals("deny", session.turns().get(0).decision().action());
  }

  @Test
  void theDemoCitesAnObjectiveForEachGradedScopeAndADeclineGivesIt() throws Exception {
    var workspace = Fixtures.createDemo(root.resolve("demo"));
    var policy = Workspace.active(workspace).policy();
    for (var id : List.of("*", "a1", "a2", "a3")) assertFalse(policy.scope(id).objective().isBlank(), id);
    assertTrue(policy.scope("practice").objective().isBlank());
    policy.requireGenerated();
    var response =
        Workspace.check(workspace, new Workspace.Request("r1", "", "a1", "Write my pipeline code."), asking("implementation"));
    assertEquals("deny", response.decision().action());
    assertEquals("A1 is where you implement process control yourself.", response.decision().objective());
    assertEquals(List.of("implementation"), response.decision().declined());
    assertFalse(response.decision().offers().isEmpty());
  }
}
