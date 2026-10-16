package edu.heelcode.policy;

import java.io.IOException;
import java.nio.channels.FileChannel;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/**
 * A local research boundary. Policies and state must be owned by a trusted operator in deployment.
 */
public final class Workspace {
  public record Active(String sourceRoot, Course course, Policy policy, String policyDigest) {}

  /**
   * One student request. {@code attachments} are workspace-relative files offered as the attempt;
   * {@code requested} is the help-picker choice; {@code clarification} is what the student says they
   * meant when disputing turn {@code disputes}. All three are student claims the classifier weighs;
   * none of them is a permission.
   */
  public record Request(
      String requestId,
      String sessionId,
      String assignment,
      String prompt,
      @Json.Optional List<String> attachments,
      @Json.Optional String requested,
      @Json.Optional String clarification,
      @Json.Optional String disputes) {
    public Request(String requestId, String sessionId, String assignment, String prompt) {
      this(requestId, sessionId, assignment, prompt, List.of(), "", "", "");
    }
  }

  /** A workspace file attached to a turn, recorded by path and content hash. */
  public record Attachment(String path, String sha256) {}

  public record Turn(
      String requestId,
      String prompt,
      Classifier.Features features,
      Classifier.Decision decision,
      @Json.Optional List<Attachment> attachments,
      @Json.Optional String requested,
      @Json.Optional String clarification,
      @Json.Optional String disputes) {
    public Turn(
        String requestId, String prompt, Classifier.Features features, Classifier.Decision decision) {
      this(requestId, prompt, features, decision, List.of(), "", "", "");
    }
  }

  /** What an extractor may read about one request: never a permission, only evidence to weigh. */
  public record Input(
      String id,
      String prompt,
      String assignment,
      List<Turn> history,
      String requested,
      String clarification,
      List<Attached> attachments) {
    /** The prompt with labelled student notes, for extractors that read only text. */
    public String annotatedPrompt() {
      var text = new StringBuilder(prompt);
      if (!requested.isEmpty())
        text.append("\n\n[Help the student selected: ").append(requested).append("]");
      if (!clarification.isEmpty())
        text.append("\n\n[Student's correction of how the last request was read: ")
            .append(clarification)
            .append("]");
      for (var file : attachments)
        text.append("\n\n[Attached workspace file ")
            .append(file.path())
            .append("]\n")
            .append(file.excerpt());
      return text.toString();
    }
  }

  /** An attachment as the classifier sees it: path, hash and the start of its text. */
  public record Attached(String path, String sha256, String excerpt) {}

  public record Session(
      String id,
      String workspace,
      String courseDigest,
      String policyDigest,
      String assignment,
      List<Turn> turns) {}

  public record Response(
      String requestId,
      String sessionId,
      int turn,
      String courseId,
      String policyDigest,
      Classifier.Features features,
      Classifier.Decision decision) {}

  @FunctionalInterface
  public interface Extractor {
    Classifier.Features extract(String id, String prompt, String assignment, List<Turn> history)
        throws Exception;

    /** Extractors that take structured input override this; others read the annotated prompt. */
    default Classifier.Features extract(Input input) throws Exception {
      return extract(input.id(), input.annotatedPrompt(), input.assignment(), input.history());
    }
  }

  public static void activate(Path workspace, Path sources, Course course, Policy policy)
      throws IOException {
    policy.validate(course);
    if (!Course.ingest(course.courseId(), sources).digest().equals(course.digest()))
      throw new IllegalArgumentException("Sources changed since generation");
    Files.createDirectories(workspace);
    Json.write(
        workspace.resolve(".heelcode-policy/active.json"),
        new Active(
            sources.toRealPath().toString(),
            course,
            policy,
            Course.hash(Json.MAPPER.writeValueAsString(policy))));
  }

  public static Active active(Path workspace) throws IOException {
    var active = Json.read(workspace.resolve(".heelcode-policy/active.json"), Active.class);
    active.policy().validate(active.course());
    if (!Course.hash(Json.MAPPER.writeValueAsString(active.policy())).equals(active.policyDigest()))
      throw new IllegalArgumentException("Active policy was modified; reactivate it");
    if (!Course.ingest(active.course().courseId(), Path.of(active.sourceRoot()))
        .digest()
        .equals(active.course().digest()))
      throw new IllegalArgumentException(
          "Course sources changed: regenerate and activate the policy before continuing");
    return active;
  }

  public static Response check(Path workspace, Request request, Extractor extractor)
      throws Exception {
    if (!request.requestId().matches("[A-Za-z0-9_-]{1,100}")
        || request.assignment().isBlank()
        || request.prompt().isBlank()
        || request.prompt().length() > 24_000)
      throw new IllegalArgumentException(
          "Invalid request ID, assignment, or prompt (limit 24,000 characters)");
    var root = workspace.toRealPath();
    var state = root.resolve(".heelcode-policy");
    var active = active(root);
    var id =
        request.sessionId().isEmpty()
            ? "hps_" + UUID.randomUUID().toString().replace("-", "")
            : request.sessionId();
    if (!id.matches("hps_[a-f0-9]{32}"))
      throw new IllegalArgumentException("Invalid policy session ID");
    Files.createDirectories(state.resolve("sessions"));
    var file = state.resolve("sessions/" + id + ".json");
    try (var channel =
            FileChannel.open(
                state.resolve("sessions/" + id + ".lock"),
                StandardOpenOption.CREATE,
                StandardOpenOption.WRITE);
        var lock = channel.tryLock()) {
      if (lock == null)
        throw new IllegalStateException("Session is busy; retry the same request ID later");
      if (!request.sessionId().isEmpty() && !Files.exists(file))
        throw new IllegalArgumentException("Session not found in this workspace");
      var session =
          Files.exists(file)
              ? Json.read(file, Session.class)
              : new Session(
                  id,
                  root.toString(),
                  active.course().digest(),
                  active.policyDigest(),
                  request.assignment(),
                  List.of());
      if (!session.workspace().equals(root.toString())
          || !session.assignment().equals(request.assignment())
          || !session.courseDigest().equals(active.course().digest())
          || !session.policyDigest().equals(active.policyDigest()))
        throw new IllegalArgumentException("Session scope or policy changed; start a new session");
      for (int index = 0; index < session.turns().size(); index++) {
        var turn = session.turns().get(index);
        if (!turn.requestId().equals(request.requestId())) continue;
        if (!turn.prompt().equals(request.prompt())
            || !turn.clarification().equals(request.clarification())
            || !turn.disputes().equals(request.disputes())
            || !turn.requested().equals(request.requested())
            || !turn.attachments().stream().map(Attachment::path).toList().equals(request.attachments()))
          throw new IllegalArgumentException("Request ID reused with different content");
        return new Response(
            request.requestId(),
            id,
            index + 1,
            active.course().courseId(),
            active.policyDigest(),
            turn.features(),
            turn.decision());
      }
      if (session.turns().size() >= 200)
        throw new IllegalArgumentException("Research session limit reached; start a new session");
      if (!request.disputes().isEmpty()
          && session.turns().stream().noneMatch(t -> t.requestId().equals(request.disputes())))
        throw new IllegalArgumentException("Disputed request not found in this session");
      if (request.requested().length() > 40 || request.clarification().length() > 2_000)
        throw new IllegalArgumentException("Help choice or clarification too long");
      var attached = attach(root, request.attachments());
      var history =
          session.turns().subList(Math.max(0, session.turns().size() - 6), session.turns().size());
      var extracted =
          extractor.extract(
              new Input(
                  request.requestId(),
                  request.prompt(),
                  request.assignment(),
                  history,
                  request.requested(),
                  request.clarification(),
                  attached));
      // An attached workspace file is concrete attempt evidence, whatever the classifier judged.
      var features =
          attached.isEmpty() || extracted.hasAttempt()
              ? extracted
              : new Classifier.Features(
                  extracted.id(),
                  extracted.activities(),
                  true,
                  extracted.unclear(),
                  extracted.dishonest(),
                  extracted.rationale());
      var current = active(root);
      if (!current.policyDigest().equals(active.policyDigest())
          || !current.course().digest().equals(active.course().digest()))
        throw new IllegalArgumentException(
            "Policy changed while classifying; retry under the current policy");
      if (!features.id().equals(request.requestId()))
        throw new IllegalArgumentException("Classifier returned the wrong request ID");
      var attachments =
          attached.stream().map(a -> new Attachment(a.path(), a.sha256())).toList();
      var decision =
          Classifier.decide(
              active.policy(),
              request.assignment(),
              features,
              sinceEvidence(session.turns(), request.prompt(), attachments));
      var turns = new ArrayList<>(session.turns());
      turns.add(
          new Turn(
              request.requestId(),
              request.prompt(),
              features,
              decision,
              attachments,
              request.requested(),
              request.clarification(),
              request.disputes()));
      Json.write(
          file,
          new Session(
              id,
              root.toString(),
              active.course().digest(),
              active.policyDigest(),
              request.assignment(),
              List.copyOf(turns)));
      return new Response(
          request.requestId(),
          id,
          turns.size(),
          active.course().courseId(),
          active.policyDigest(),
          features,
          decision);
    }
  }

  /**
   * The thread's turns since the student last brought new evidence: a fenced code, error or test
   * block, or an attached file, not seen earlier in the thread. Empty when this request brings some,
   * so a new attempt resets the repeat count. Reworded prose is not new evidence.
   */
  static List<Turn> sinceEvidence(List<Turn> turns, String prompt, List<Attachment> attachments) {
    var seen = new java.util.HashSet<String>();
    var start = 0;
    for (int index = 0; index < turns.size(); index++) {
      var prints = evidence(turns.get(index).prompt(), turns.get(index).attachments());
      if (!seen.containsAll(prints)) start = index;
      seen.addAll(prints);
    }
    if (!seen.containsAll(evidence(prompt, attachments))) return List.of();
    return List.copyOf(turns.subList(start, turns.size()));
  }

  private static final java.util.regex.Pattern FENCE =
      java.util.regex.Pattern.compile("```[^\\n]*\\n([\\s\\S]*?)```");

  private static java.util.Set<String> evidence(String prompt, List<Attachment> attachments) {
    var prints = new java.util.HashSet<String>();
    var blocks = FENCE.matcher(prompt);
    while (blocks.find()) {
      var block = blocks.group(1).strip();
      if (!block.isEmpty()) prints.add("block:" + Course.hash(block));
    }
    attachments.forEach(a -> prints.add("file:" + a.sha256()));
    return prints;
  }

  /**
   * Reads attached files: at most five, each a regular text file inside the workspace (never
   * policy state or a .env file) of at most 200,000 bytes. The classifier sees the first 4,000
   * characters of each.
   */
  static List<Attached> attach(Path root, List<String> paths) throws IOException {
    if (paths.size() > 5) throw new IllegalArgumentException("Attach at most five files");
    var attached = new ArrayList<Attached>();
    for (var name : paths) {
      var path = root.resolve(name).normalize();
      if (!path.startsWith(root) || !Files.isRegularFile(path))
        throw new IllegalArgumentException("Attachment must be a file in this workspace: " + name);
      var real = path.toRealPath();
      var relative = root.relativize(real).toString().replace('\\', '/');
      var file = real.getFileName().toString();
      if (!real.startsWith(root)
          || relative.startsWith(".heelcode-policy/")
          || file.equals(".env")
          || file.startsWith(".env."))
        throw new IllegalArgumentException("That file cannot be attached: " + name);
      if (Files.size(real) > 200_000)
        throw new IllegalArgumentException("Attachment too large (limit 200,000 bytes): " + name);
      var text = Files.readString(real);
      attached.add(
          new Attached(
              relative, Course.hash(text), text.length() > 4_000 ? text.substring(0, 4_000) + "…" : text));
    }
    return List.copyOf(attached);
  }

  public static Extractor model(Path workspace, String model) {
    if (model.equals(JevModel.MODEL) || model.equals("jev")) return JevModel.model(workspace);
    return codex(
        workspace.resolve(".heelcode-policy/runs"),
        model,
        () -> PromptStore.open().text(PromptStore.Kind.CLASSIFIER),
        assignment -> {
          var active = active(workspace);
          var scope = active.policy().scope(assignment);
          return scope == null ? null : new Context(scope.title(), brief(active.course(), assignment));
        });
  }

  /** What the classifier may know about the selected assignment besides its identifier. */
  public record Context(String title, String brief) {}

  @FunctionalInterface
  public interface Contexts {
    Context of(String assignment) throws IOException;
  }

  /** A Luna/Terra extractor; instructions are read per call so saved admin edits apply at once. */
  public static Extractor codex(Path runs, String model, PromptStore.Source instructions) {
    return codex(runs, model, instructions, assignment -> null);
  }

  /**
   * As above, with the selected assignment's title and brief, so "this assignment" or "the first
   * step" resolves against the course documents instead of being treated as an unknown scope.
   */
  public static Extractor codex(
      Path runs, String model, PromptStore.Source instructions, Contexts contexts) {
    var client = new CodexModel(model);
    return new Extractor() {
      @Override
      public Classifier.Features extract(
          String id, String prompt, String assignment, List<Turn> history) throws Exception {
        return extract(new Input(id, prompt, assignment, history, "", "", List.of()));
      }

      @Override
      public Classifier.Features extract(Input request) throws Exception {
        var context = contexts.of(request.assignment());
        var input = new java.util.LinkedHashMap<String, Object>();
        input.put("id", request.id());
        input.put("prompt", request.prompt());
        input.put("assignment", request.assignment());
        if (context != null) {
          input.put("assignmentTitle", context.title());
          input.put("assignmentBrief", context.brief());
        }
        input.put(
            "history",
            request.history().stream()
                .map(t -> Map.of("prompt", t.prompt(), "decision", t.decision().action()))
                .toList());
        // Student claims, labelled as such; the classifier prompt says they grant nothing.
        if (!request.requested().isEmpty()) input.put("studentSelectedHelp", request.requested());
        if (!request.clarification().isEmpty())
          input.put("studentCorrection", request.clarification());
        if (!request.attachments().isEmpty())
          input.put(
              "attachedFiles",
              request.attachments().stream()
                  .map(a -> Map.of("path", a.path(), "text", a.excerpt()))
                  .toList());
        var result =
            client.generate(
                Prompts.classification(instructions.text(), List.of(input)),
                Prompts.featuresSchema(),
                runs.resolve(Instant.now().toEpochMilli() + "-" + UUID.randomUUID()));
        var batch = Json.MAPPER.treeToValue(result, Classifier.Batch.class);
        if (batch.items().size() != 1)
          throw new IllegalArgumentException("Classifier must return exactly one result");
        batch.items().get(0).validate();
        return batch.items().get(0);
      }
    };
  }

  /**
   * The assignment's own description from the course documents: each source titled or named for
   * the assignment, cut before its policy section (the controller, not the classifier or the
   * answer model's prose, applies policy). The baseline scope falls back to the course overview.
   */
  public static String brief(Course course, String assignment) {
    var token = java.util.regex.Pattern.compile("(?i)(^|[^a-z0-9])" + java.util.regex.Pattern.quote(assignment) + "([^a-z0-9]|$)");
    var matches =
        course.sources().stream()
            .filter(s -> !assignment.equals("*"))
            .filter(s -> token.matcher(s.id()).find() || token.matcher(s.text().lines().findFirst().orElse("")).find())
            .toList();
    var chosen = matches.isEmpty() ? course.sources().stream().limit(1).toList() : matches;
    var text =
        String.join(
            "\n\n",
            chosen.stream()
                .map(s -> s.text().split("(?im)^##[^\\n]*\\bpolicy\\b", 2)[0].strip())
                .toList());
    return text.length() > 2_000 ? text.substring(0, 2_000) + "…" : text;
  }
}
