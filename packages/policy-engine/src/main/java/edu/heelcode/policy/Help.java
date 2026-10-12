package edu.heelcode.policy;

import java.util.Collection;
import java.util.List;
import java.util.Map;
import java.util.stream.Stream;

/**
 * The kinds of help in student-facing words, and which allowed help to offer after a decline. The
 * controller owns this so the CLI, the JSONL pipe and the desktop app give the same next steps.
 */
public final class Help {
  /** One allowed next step: the activity, whether it needs an attempt, and how to start it. */
  public record Offer(String activity, boolean requireAttempt, String label, String starter) {}

  /** Button text for each kind of help. */
  public static final Map<String, String> LABEL =
      Map.ofEntries(
          Map.entry("concept", "Explain the concept"),
          Map.entry("hint", "Give me a hint"),
          Map.entry("debug", "Debug my code"),
          Map.entry("test_design", "Plan test cases"),
          Map.entry("test_code", "Help write tests"),
          Map.entry("pseudocode", "Outline an approach"),
          Map.entry("implementation", "Write code with me"),
          Map.entry("full_solution", "Work a full example"),
          Map.entry("writeup", "Help with my writeup"),
          Map.entry("logistics", "Ask a course question"),
          Map.entry("example", "Show a similar example"));

  /** "I can …" phrases for prose that lists what is allowed. */
  public static final Map<String, String> PHRASE =
      Map.ofEntries(
          Map.entry("concept", "explain the concepts"),
          Map.entry("hint", "give you a hint"),
          Map.entry("debug", "help debug code you've written"),
          Map.entry("test_design", "help you plan test cases"),
          Map.entry("test_code", "help write tests"),
          Map.entry("pseudocode", "outline an approach"),
          Map.entry("implementation", "write code with you"),
          Map.entry("full_solution", "work a full example"),
          Map.entry("writeup", "help with your writeup"),
          Map.entry("logistics", "answer course questions"),
          Map.entry("example", "work an example of a different problem"));

  /** What a declined request asked HeelCode to produce, as a noun phrase. */
  public static final Map<String, String> OUTPUT =
      Map.ofEntries(
          Map.entry("concept", "explanations"),
          Map.entry("hint", "hints"),
          Map.entry("debug", "debugging"),
          Map.entry("test_design", "test design"),
          Map.entry("test_code", "runnable tests"),
          Map.entry("pseudocode", "solution pseudocode"),
          Map.entry("implementation", "solution code"),
          Map.entry("full_solution", "complete solutions"),
          Map.entry("writeup", "submission-ready writing"),
          Map.entry("logistics", "logistics answers"),
          Map.entry("example", "worked examples"));

  /** The start of a message that asks for this help; the student finishes it before sending. */
  public static final Map<String, String> STARTER =
      Map.ofEntries(
          Map.entry("concept", "Can you explain the idea behind "),
          Map.entry("hint", "Could you give me a conceptual hint about "),
          Map.entry("debug", "Here's what I tried, what I expected, and what actually happened: "),
          Map.entry("test_design", "What cases should I think about when testing "),
          Map.entry("test_code", "Help me write tests for "),
          Map.entry("pseudocode", "Can you outline an approach for "),
          Map.entry("implementation", "Help me implement "),
          Map.entry("full_solution", "Show me a complete worked example of "),
          Map.entry("writeup", "Help me draft "),
          Map.entry("logistics", "Quick course question: "),
          Map.entry("example", "Can you show a worked example of a similar problem to "));

  /**
   * For each kind of help, the allowed help closest to it, nearest first. A declined request is
   * answered with the nearest help the assignment allows, not with a fixed list.
   */
  static final Map<String, List<String>> NEAR =
      Map.ofEntries(
          Map.entry("full_solution", List.of("pseudocode", "hint", "debug", "concept", "example")),
          Map.entry("implementation", List.of("pseudocode", "hint", "debug", "concept", "example")),
          Map.entry("pseudocode", List.of("hint", "concept", "test_design", "example")),
          Map.entry("test_code", List.of("test_design", "hint", "concept")),
          Map.entry("debug", List.of("hint", "concept", "test_design")),
          Map.entry("writeup", List.of("concept", "hint", "logistics")),
          Map.entry("test_design", List.of("concept", "hint", "example")),
          Map.entry("hint", List.of("concept", "example")),
          Map.entry("concept", List.of("hint", "example")),
          Map.entry("example", List.of("concept", "hint")),
          Map.entry("logistics", List.of("concept")));

  /** Fill order when nothing near is allowed. Complete solutions and writing are never fillers. */
  static final List<String> FILL =
      List.of(
          "concept",
          "hint",
          "debug",
          "test_design",
          "example",
          "pseudocode",
          "test_code",
          "implementation",
          "logistics");

  /**
   * Up to three allowed next steps for a request about {@code around}, which are never offered
   * themselves. Steps offered earlier in the same struggle are dropped while others remain, so a
   * repeated request gets different help rather than the same list.
   */
  public static List<Offer> offers(
      Policy.Scope scope, Collection<String> around, Collection<String> offeredBefore) {
    if (scope == null) return List.of();
    var order =
        Stream.concat(
                around.stream().flatMap(a -> NEAR.getOrDefault(a, List.of()).stream()),
                FILL.stream())
            .distinct()
            .filter(a -> !around.contains(a))
            .filter(a -> allowed(scope, a))
            .toList();
    var fresh = order.stream().filter(a -> !offeredBefore.contains(a)).toList();
    return (fresh.isEmpty() ? order : fresh)
        .stream().limit(3).map(a -> offer(a, scope.rule(a).requireAttempt())).toList();
  }

  public static Offer offer(String activity, boolean requireAttempt) {
    return new Offer(
        activity,
        requireAttempt,
        LABEL.getOrDefault(activity, activity),
        STARTER.getOrDefault(activity, ""));
  }

  /** "solution code or runnable tests". */
  public static String outputs(Collection<String> activities) {
    return activities.isEmpty()
        ? "help with this"
        : String.join(" or ", activities.stream().map(a -> OUTPUT.getOrDefault(a, a)).toList());
  }

  /** "explain the concepts, give you a hint, or help debug code you've written". */
  public static String phrases(List<Offer> offers) {
    var parts = offers.stream().map(o -> PHRASE.getOrDefault(o.activity(), o.label())).toList();
    if (parts.size() < 2) return String.join("", parts);
    return String.join(", ", parts.subList(0, parts.size() - 1))
        + (parts.size() > 2 ? "," : "")
        + " or "
        + parts.get(parts.size() - 1);
  }

  private static boolean allowed(Policy.Scope scope, String activity) {
    var rule = scope.rule(activity);
    return rule != null && rule.effect().equals("allow");
  }
}
