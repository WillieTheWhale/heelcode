package edu.heelcode.policy;

import java.io.File;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

/** Model choices a frontend may offer, and why one is unavailable on this machine. */
public final class Models {
  public record Choice(String id, String label, String detail) {}

  public static final String JEV = JevModel.MODEL;
  public static final String ADMISSION_ONLY = "admission-only";

  public static final List<Choice> CLASSIFIERS =
      List.of(
          new Choice("gpt-5.6-luna", "Luna", "Codex sign-in · structured extraction"),
          new Choice("gpt-5.6-terra", "Terra", "Codex sign-in · structured extraction"),
          new Choice(JevModel.MODEL, "Jev", "TypeSafe · 13 typed Noul judgments"));

  /** Answer models run inside the HeelCode (OpenCode) agent, on whichever provider it signs in to. */
  public static final List<Choice> ANSWERS =
      List.of(
          new Choice("openai/gpt-5.6-luna", "Luna", "HeelCode · ChatGPT sign-in"),
          new Choice("openai/gpt-5.6-terra", "Terra", "HeelCode · ChatGPT sign-in"),
          new Choice("opencode/gpt-5.6-luna", "Luna", "HeelCode · OpenCode Zen"),
          new Choice("opencode/gpt-5.6-terra", "Terra", "HeelCode · OpenCode Zen"),
          new Choice(ADMISSION_ONLY, "Policy check only", "No answer model is called"));

  /** The provider an answer model runs on, as a short composer detail ("Zen"), or "". */
  public static String provider(String id) {
    if (id.startsWith("opencode/")) return "Zen";
    if (id.startsWith("openai/")) return "ChatGPT";
    return "";
  }

  /** An expired or rejected credential: only signing HeelCode in again fixes it. */
  public static boolean signIn(String error) {
    var text = error == null ? "" : error.toLowerCase(java.util.Locale.ROOT);
    return text.contains("api key has expired") || text.contains("invalid api key") || text.contains("unauthorized") || text.contains("token has expired");
  }

  /** A provider's plan limit, which no retry fixes; the app offers another provider instead. */
  public static boolean quota(String error) {
    var text = error == null ? "" : error.toLowerCase(java.util.Locale.ROOT);
    return text.contains("usage limit") || text.contains("quota") || text.contains("insufficient credits");
  }

  /** Null when usable; otherwise a short reason suitable for a tooltip. */
  public static String unavailable(String classifier) {
    if (classifier.equals(JevModel.MODEL) || classifier.equals("jev"))
      return JevModel.available() ? null : "Set TYPESAFE_API_KEY or add a session key";
    return onPath("codex") ? null : "Install the Codex CLI and sign in";
  }

  public static boolean onPath(String executable) {
    var path = System.getenv("PATH");
    if (path == null) return false;
    for (var directory : path.split(File.pathSeparator)) {
      if (directory.isBlank()) continue;
      var candidate = Path.of(directory, executable);
      if (Files.isRegularFile(candidate) && Files.isExecutable(candidate)) return true;
    }
    return false;
  }

  public static String label(String id) {
    return CLASSIFIERS.stream()
        .filter(choice -> choice.id().equals(id))
        .findFirst()
        .or(() -> ANSWERS.stream().filter(choice -> choice.id().equals(id)).findFirst())
        .map(Choice::label)
        .orElse(id);
  }
}
