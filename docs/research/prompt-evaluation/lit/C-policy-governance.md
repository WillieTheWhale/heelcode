# Lane C: AI-in-education policy and governance

Prepared 2026-11-05 for the Heelcode prompt-evaluation paper ("System prompts for an educational coding-agent policy engine"). This lane covers what institutional, national and international policy says about AI in education, and what empirical research shows about how AI-use policies are written, communicated, followed and enforced. Each source is read for two design questions:

- **(a) Classifier prompt.** How should the allow / deny / needs-clarification decision handle ambiguity, contestability, transparency and fairness?
- **(b) Tutor response prompt.** What should the tutor say when it denies help?

## Method and access codes

Sources were located by web search and checked against official sites or publisher records. Every DOI in `C-policy-governance.bib` was resolved against the Crossref API on 2026-11-05. Quotations are limited to short phrases. Access codes:

- **F**: the full text was retrieved and read, either directly or through a summarising fetch tool.
- **P**: the official landing page, an abstract or an official summary was read, but not the full text.
- **S**: the content is known only from secondary coverage (press, law-firm notes, library records or other summaries).
- **A**: abstract only (a publisher paywall or a 403 response blocked the full text).

Three keys (`lau2023`, `aias2025`, `gordon2026`) are reused unchanged from `docs/research/education-policy-review/references.bib` and need deduplication on merge. The lane's web-search budget ran out before two final checks (see "Unverified or partially verified items" at the end).

---

## 1. Thematic synthesis

### 1.1 Guidance converges on human agency, local authority and transparency

UNESCO's 2023 guidance is the anchor international document [miao2023guidance]. It asks governments to regulate GenAI, protect data privacy and set an age limit for independent conversations with GenAI platforms. Most relevant to Heelcode, it calls on institutions to validate GenAI systems for ethical and pedagogical appropriateness before deployment, within a human-centred approach. UNESCO's 2024 competency frameworks move the emphasis from prohibition to literacy. The student framework has 12 competencies across four aspects: human-centred mindset, ethics of AI, AI techniques and applications, and AI system design [miao2024students]. The teacher framework has 15 competencies across five dimensions [miao2024teachers].

The OECD's *Digital Education Outlook 2023* has a comparative chapter on emerging GenAI governance in 18 countries and a chapter on algorithmic bias [oecd2023outlook]. The 2026 edition concludes that GenAI supports learning when it is guided by explicit pedagogical design [oecd2026outlook]. It warns that general-purpose chatbots can raise task performance without producing learning, and it recommends purpose-built educational tools. A Council of Europe report examines AI and education through human rights, democracy and the rule of law, stressing learner agency, privacy and dignity [holmes2022coe].

US federal guidance changed emphasis between administrations, and both phases matter to Heelcode:

- **2023–2024 (risk and civil-rights framing).** The Office of Educational Technology's (OET) 2023 report made "humans in the loop" its first recommendation [usdoe2023future]. Its 2024 developer guide (read in full) gives five recommendations: designing for teaching and learning; evidence of rationale and impact; advancing equity and protecting civil rights; safety and security; and transparency and earning trust [usdoe2024developers]. The guide names "algorithmic discrimination" as a risk. It also names an underprepared-user risk, in which human decision makers defer to algorithms. It gives test-proctoring systems suspected of unfairly disciplining non-white students as an example of a bias risk. OET was eliminated in March 2025, and both documents survive only as archives.
- **2025–2026 (promotional framing).** Executive Order 14277 (90 FR 17519) creates a White House Task Force on AI Education and a Presidential AI Challenge, and directs guidance on using grant funds [whitehouse2025aieducation]. ED's Dear Colleague Letter of 22 July 2025 says AI uses such as tutoring are eligible for federal funds and lists responsible-use principles, including "educator-led" [usdoe2025dearcolleague]. ED's final supplemental priority (91 FR 18774, effective 13 May 2026) requires compliance with privacy and civil-rights law [usdoe2026priority]. It declines to require parental notification, leaving that to states and localities, and points back to the 2025 guidance that stakeholders should understand how systems function.

NIST's AI Risk Management Framework [nist2023rmf] and Generative AI Profile [nist2024genai] are voluntary and sector-neutral. The framework names seven trustworthiness characteristics, including "accountable and transparent", "explainable and interpretable" and "fair with harmful bias managed", and stresses that they trade off against each other. The profile lists twelve GenAI-specific risks, among them confabulation, harmful bias and homogenization, human–AI configuration, and data privacy. For Heelcode these frameworks supply vocabulary for an evaluation rubric, not obligations.

The UK and Australian documents add the higher-education view:

- **UK Department for Education (DfE)** [dfe2025genai]. The guidance (first published 2023, last updated August 2025) recommends against entering personal data into GenAI tools and requires staff to use professional judgement. It also expects schools to be open about automated decision-making and profiling.
- **Russell Group** [russellgroup2023principles]. One of its five principles is that "universities will ensure academic rigour and integrity is upheld". The group pairs that principle with an environment where students can ask about appropriate use, and discuss difficulties, without fear of penalty.
- **TEQSA** [lodge2023teqsa]. The Australian regulator sets out two principles. Assessment should equip students to participate ethically in a society pervaded by AI. Trustworthy judgements of learning need multiple, inclusive and contextualised approaches, with assessment secured at meaningful points in a program.

**Convergence.** Humans keep decision authority. Learners are told what role AI plays. Permitted use is defined locally, usually by the instructor. Equity and privacy are explicit. None of these documents says what an automated gatekeeper should say when it refuses a request. That gap is the one Heelcode's prompts fill.

### 1.2 Binding law as a benchmark: the EU AI Act

Regulation (EU) 2024/1689 [eu2024aiact] contains the most specific legal statement of what an educational AI gatekeeper owes students:

- **Annex III, point 3 (high-risk uses).** Education systems are high-risk when they are used to:
  - determine access or admission;
  - evaluate learning outcomes, "including when those outcomes are used to steer the learning process";
  - assess the appropriate level of education;
  - monitor and detect "prohibited behaviour of students during tests".
- **Article 6(3) (exemption).** An Annex III system is not high-risk if it does not materially influence decisions: for example, if it performs a narrow procedural task or a task preparatory to an assessment. The exemption never applies when the system profiles natural persons.
- **Article 5(1)(f) (prohibition).** Inferring emotions in educational institutions is prohibited, except for medical or safety reasons. Through the Act's definition of emotion recognition systems, the prohibition is generally read as covering inference from biometric data. Inferring affect from chat text is therefore probably not caught, but the legislative signal is clear.
- **Article 14 (human oversight).** Overseers of high-risk systems must be able to interpret outputs, stay aware of automation bias, and disregard, override or reverse an output.
- **Article 50(1) (transparency).** People interacting directly with an AI system must be told so, unless that is obvious.
- **Article 86 (explanation).** People affected by decisions based on Annex III outputs have a right to "clear and meaningful explanations" of the AI system's role.

**Timeline.** The Act entered into force on 1 August 2024. The prohibitions have applied since 2 February 2025, and the general-purpose AI obligations since 2 August 2025. The Digital Omnibus on AI, Regulation (EU) 2026/1744, changed several dates [eu2026omnibus]. It was adopted on 8 July 2026, published on 24 July and in force from 27 July:

- Annex III high-risk obligations moved to 2 December 2027, and Annex I obligations to 2 August 2028.
- Article 50 transparency duties still apply from 2 August 2026. A transitional period to 2 December 2026 covers marking synthetic content from systems already on the market.
- The Article 4 AI-literacy duty was narrowed to taking supporting measures.

These omnibus details come from secondary sources only; EUR-Lex was not read.

**Implication.** The Act does not bind UNC, but it is the strictest available benchmark. Heelcode's classifier comes closest to point 3(d) if it is deployed during timed assessments, and to 3(b) if its outputs steer learning based on an evaluation of the learner. A rule-matching request classifier that does not profile students has a plausible Article 6(3) "narrow procedural task" argument, but that classification is a legal question this review does not settle. The robust design posture is to behave as if Articles 14, 50 and 86 applied:

- disclose that the system is AI;
- explain the system's role in each decision;
- let a human override the decision;
- avoid learner profiling and affect inference.

### 1.3 North Carolina and UNC-Chapel Hill

**NC Department of Public Instruction (DPI)** [ncdpi2024genai]. The department released its PK-13 guidance on 16 January 2024 as a living document, the fourth state to issue such guidance. Per secondary summaries, the guidance:

- rejects bans and offers an acceptable-use scale;
- strongly recommends against AI detectors, citing false positives and harm to non-native English writers;
- advises talking with the student when a concern arises and treating misuse as a teaching moment;
- says consequences should be stated in advance.

The guidance covers K-12, but it describes the official state position under which most incoming UNC students were schooled.

**UNC-Chapel Hill guidelines** [unccas2023guidelines] (read in full). The Provost's UNC Generative AI Committee and the College's AI Committee issued *Student Use Guidelines for Generative AI*. The College's September 2023 cover letter required College instructors to include a Student AI Use statement from Spring 2024. It "strongly recommended" listing which uses are permitted, noting that permissions may vary from assignment to assignment. The principles are:

- "AI should help you think, not think for you."
- Course rules "are to be determined by the course instructor", whom students should consult when unsure.
- Students are fully responsible for the work they submit.
- AI use must be "open and documented".
- Confidential or personal data must not be entered into public tools.

The template offers two options: no AI use permitted, or an enumerated list of permitted categories (brainstorming, research, outlining, drafting, revising and so on).

**UNC Student Code of Conduct** [unc2024conduct]. The Code is the binding layer. Effective 16 August 2024, it superseded the Instrument of Student Judicial Governance and the Honor System. It defines academic misconduct to include "using unauthorized materials or methods", with AI named as an example "when prohibited". It also expects students to identify allowable materials by consulting faculty. The 2023 guidelines' "Honor System referral" language is therefore out of date. Heelcode prompts should name no disciplinary process at all.

**FERPA** [congress1974ferpa]. When student prompts and decision logs are linked to identifiable students and maintained by or for the institution, they can become education records. Disclosure to a vendor then depends on the school-official exception (34 CFR 99.31(a)(1)): a legitimate educational interest, direct control by the institution, and limits on use. Whether a particular log qualifies depends on how it is maintained. The prompt-level implications are:

- collect the minimum data needed;
- never solicit personal information;
- never generate misconduct labels that could enter a record.

### 1.4 Assessment-policy frameworks

**AI Assessment Scale (AIAS).** The 2024 version has five levels: no AI; idea generation and structuring; editing; task completion with human evaluation; and full AI [perkins2024aias]. The 2025 revision relabels them as No AI, AI Planning, AI Collaboration, Full AI and AI Exploration [aias2025]. It treats the levels as non-hierarchical, and its stated purposes are student–teacher dialogue and assessment redesign.

**Two-lane approach (University of Sydney)** [liu2023twolane].

- *Rationale.* Take-home tasks cannot be made AI-proof.
- *Lanes.* Lane 1 assessments are secured and supervised. Lane 2 assessments are open, with AI use acknowledged.
- *Adoption.* Sydney made AI permitted by default from Semester 1 2025 (except exams) and adopted the two lanes from Semester 2 2025. Its guidance treats an unsecured task that bans AI as invalid.

**Structural versus discursive change.** Corbin, Dawson and Liu distinguish *discursive* changes (rules and instructions) from *structural* changes to how a task works [corbin2025talk]. They argue that discursive approaches depend on compliance with rules that cannot be enforced.

**Computing education.**

- The ACM Task Force supports objective-specific rules alongside assessment redesign, although its survey has a self-selected sample [gordon2026].
- Lau and Guo interviewed 20 introductory-programming instructors in nine countries [lau2023]. In the short term, many planned to ban GenAI or reduce the weight of unproctored work. In the long term, they split between resisting GenAI and embracing it.
- The ITiCSE 2023 working group combined a review of 71 papers, a survey spanning 20 countries and 22 educator interviews, and offered ethics guidance grounded in the ACM Code of Ethics [prather2023robots].

**Implication.** Heelcode runs in unsupervised labs, which are lane-2 settings. Its classifier is a *discursive* mechanism: it communicates the rule at the point of need. It cannot secure assessment validity, because students have other tools. It should therefore be framed and evaluated as a policy-aligned learning support, not as a security control. Its policy schema should represent permissions per assignment, in AIAS-like levels.

### 1.5 How institutional and course policies are written

- **Top-ranked universities** [moorhouse2023guidelines]. Just under half of the top 50 universities had public guidance on GenAI in assessment. That guidance clustered on academic integrity, assessment design and communicating with students.
- **US R1 universities** [mcdonald2025policies]. Of 116 institutions, 63% encouraged GenAI use and 56% provided sample syllabi. Guidance focused on writing; references to code or STEM activities were infrequent and often vague.
- **Global sample** [jin2025global]. Across 40 universities in six regions, policies focused on integrity, teaching and equity. Gaps remained on data privacy and equitable access. The authors call for clear communication channels.
- **Hong Kong policy framework** [chan2023framework]. Based on surveys of 457 students and 180 teachers and staff, Chan proposes a policy framework with pedagogical, governance and operational dimensions.
- **Computing syllabi** [ali2025syllabi]. In 98 computing syllabi from 54 R1 institutions, GenAI rules sat mostly inside academic-integrity sections, and most prohibited or restricted use.

**Implication.** The policy text that Heelcode compiles will often be restrictive, couched in integrity language, and silent on code-specific activities such as explaining an error, writing tests or debugging. Ambiguity is the normal case, not an edge case. Integrity framing in the source text also invites the model to adopt an enforcement voice, so the prompts must deliberately keep that voice out.

### 1.6 Do students know the rules, and do they follow them?

- **Digital Education Council** [dec2024survey]. Of 3,839 students in 16 countries, 86% use AI and 58% feel they lack sufficient AI knowledge. According to coverage of the survey, 86% were not fully aware of their university's AI guidelines and reported conflicting rules between classes.
- **Common Sense Media** [madden2024dawn]. About six in ten US teens said their school had no AI rules or that they were unsure whether it had any. Of teens who used GenAI for school assignments, 46% did so without the teacher's permission.
- **Tyton Partners survey (2023)** [campustech2023tyton]. 51% of students said they would keep using AI writing tools even if prohibited, and only 3% of institutions had a formal policy.
- **Accused students** [gorichanaz2023accused]. Students reported inconsistencies between rules, for example Grammarly being encouraged while ChatGPT was banned.

**Implication.** A denial is often the first time a student meets the rule, so the tutor's denial is itself an act of policy communication. Non-compliance is common and unconstrained tools are one tab away. A denial that is hostile, or that leaves the student with nothing useful, invites the student to leave Heelcode for a tool with no policy at all.

### 1.7 Enforcement, detection and procedural justice

Early commentary recommended policies, training and detection [cotton2023chatting]. A PRISMA review organises the 2021–2024 literature into themes and sets out a research agenda [bittle2025integrity]. The empirical detection evidence is consistently negative:

- **Bias against non-native writers** [liang2023detectors]. Seven detectors averaged a 61.22% false-positive rate on 91 human-written TOEFL essays. Eighteen of the essays were flagged by all seven detectors. Enhancing the essays' vocabulary cut the false-positive rate to 11.77%, which shows the detectors respond to surface style rather than authorship.
- **Fourteen tools tested** [weberwulff2023testing]. The tools were "neither accurate nor reliable", leaned towards labelling text as human-written, and degraded under obfuscation.
- **Simple bypass techniques** [perkins2024bypass]. Baseline accuracy was 39.5%, falling to 17.4% under simple manipulations. The authors conclude that detectors cannot be recommended for determining violations.
- **Disparities in false flags** [madden2024dawn]. 10% of teens reported having work wrongly flagged as AI-generated: about 20% of Black teens, against 7% of white and 10% of Latino teens.
- **Students' accounts** [gorichanaz2023accused]. In 49 Reddit posts by students accused of using ChatGPT, 38 posters denied using it. The posts centred on fear of false accusation.

On procedural justice, two surveys of Polish students (N=315 and a representative N=751) found that fair *treatment* predicted the perceived legitimacy of university authorities more strongly than fair *outcomes* [glowczewski2023injustice]. Contestability research finds that the ability to contest algorithmic decisions is valued as a protection for individuals, and argues for designing it in from the start rather than relying only on review after the fact [lyons2021contestability].

**Implication.** Heelcode's classifier is not an authorship detector: it matches a *request* against a *rule*. It still shares the detectors' structural risks:

- base-rate errors;
- sensitivity to surface style;
- the temptation to read a decision as evidence about the student.

**Design response.** Never present a decision as evidence of misconduct. Test for invariance to non-native phrasing. Make errors cheap to correct. Procedural-justice research adds four elements: explain the rule, give the student a voice (clarification or appeal), stay neutral (the same rule yields the same outcome), and stay respectful.

### 1.8 Algorithmic fairness in education

Baker and Hawn document algorithmic bias in education by race and ethnicity, gender and nationality, and for less-studied groups [baker2022bias]. They propose moving from unknown to known bias, and from fairness to equity. Kizilcec and Lee locate fairness threats at three stages, measurement, model learning and action, and contrast statistical, similarity-based and causal definitions of fairness [kizilcec2022fairness]. The OECD's 2023 bias chapter [oecd2023outlook], ED's 2024 guide [usdoe2024developers] and NIST's "harmful bias managed" characteristic [nist2023rmf] all treat bias audits as a developer responsibility.

**Implication.** Heelcode has no demographic data, so group-fairness audits are infeasible. Counterfactual, similarity-based tests are feasible: the same request in different English varieties should get the same decision. These tests also target the documented detector failure mode. At the action stage, a wrongful denial costs students with weaker English or less help-seeking confidence more, so wrongful-denial rates and clarification burden should be compared across language variants.

---

## 2. Per-source table

| Key | Requirement / finding relevant to Heelcode | Evidence type | Access |
|---|---|---|---|
| miao2023guidance | Validate GenAI for ethical and pedagogical fit; human agency; privacy; age limit for independent use | Intergovernmental guidance | P/S |
| miao2024students | 12 student competencies incl. ethics of AI and human-centred mindset | Competency framework | P |
| miao2024teachers | 15 teacher competencies across 5 dimensions | Competency framework | P/S |
| oecd2023outlook | 18-country GenAI governance chapter; algorithmic-bias chapter with policy recommendations | International report | P |
| oecd2026outlook | GenAI helps learning only with pedagogical design; recommends purpose-built tools | International report | P/S |
| usdoe2023future | "Humans in the loop" first of seven recommendations; flags algorithmic discrimination | Federal guidance (archived) | P/S |
| usdoe2024developers | 5 developer recommendations; equity and civil rights; transparency builds trust; automation-bias risk | Federal guidance (archived) | F |
| whitehouse2025aieducation | EO 14277: task force, AI Challenge, guidance on grant funds; promotional, no gatekeeping rules | Executive order | P |
| usdoe2025dearcolleague | Federal funds may support AI tutoring; responsible-use principles incl. educator-led | Federal guidance letter | S |
| usdoe2026priority | Final AI priority: comply with privacy and civil-rights law; no parental-notification mandate | Final agency priority (Federal Register) | F |
| eu2024aiact | Annex III(3) education high-risk; Art. 5(1)(f), 6(3), 14, 50, 86 | Binding law (EU) | F (articles) |
| eu2026omnibus | Annex III obligations delayed to 2 Dec 2027; Art. 50 from 2 Aug 2026 | Binding law (EU amendment) | S |
| nist2023rmf | Seven trustworthiness characteristics; tradeoffs among them | Voluntary framework | P |
| nist2024genai | 12 GenAI risks incl. confabulation, harmful bias, human–AI configuration | Voluntary profile | P/S |
| holmes2022coe | AI&ED through human rights; privacy, agency, dignity | Council of Europe report | P |
| dfe2025genai | No personal data in GenAI tools; professional judgement; openness on automated decisions | National guidance (England) | F |
| russellgroup2023principles | Uphold integrity while letting students ask about use without fear | Sector principles (UK) | F |
| lodge2023teqsa | Multiple, inclusive approaches; security at meaningful program points | Regulator guidance (Australia) | P/S |
| ncdpi2024genai | Living PK-13 guidance; against AI detectors; misuse as a teaching moment | State guidance (NC) | P/S |
| unccas2023guidelines | Instructor sets rules; consult when unclear; open, documented use; per-assignment variation | Institutional guidance (UNC) | F |
| unc2024conduct | Unauthorized AI "when prohibited" is misconduct; students consult faculty on allowable materials | Binding institutional policy | F |
| congress1974ferpa | Education records; school-official exception with direct-control and use limits | US federal law | P |
| perkins2024aias | Five-level scale to communicate permitted AI use per task | Conceptual framework | P/S |
| aias2025 | Revised non-hierarchical levels; aimed at dialogue and redesign | Conceptual framework | reused |
| liu2023twolane | Unsecured tasks cannot ban AI; secured lane vs open lane | Institutional framework | P |
| corbin2025talk | Discursive rules rely on unenforceable compliance; structural redesign needed | Conceptual argument | P/S |
| gordon2026 | Objective-specific rules alongside assessment redesign | Professional task-force report | reused |
| lau2023 | 20 instructors: short-term bans, long-term split between resisting and embracing | Interview study | reused |
| prather2023robots | Review, 20-country survey, 22 interviews; ethics and policy advice | Working-group report | P |
| moorhouse2023guidelines | Under half of top-50 universities had guidance; integrity, design, communication | Content analysis | P |
| mcdonald2025policies | 116 R1s: 63% encourage use; code/STEM guidance vague | Content analysis | P |
| jin2025global | 40 universities: privacy and equitable-access gaps; need clear channels | Content analysis | P |
| chan2023framework | Pedagogical, governance and operational policy dimensions | Mixed-methods survey | P |
| ali2025syllabi | 98 computing syllabi: rules inside integrity sections; mostly restrictive | Content analysis (CS) | P |
| dec2024survey | 3,839 students: 86% use AI; most not fully aware of their university's guidelines | Student survey (non-probability) | P/S |
| madden2024dawn | About 6 in 10 teens report no rules or are unsure; Black teens more often wrongly flagged | National survey | S |
| campustech2023tyton | 51% would use AI even if prohibited; 3% of institutions had a formal policy | Survey (trade report) | S |
| cotton2023chatting | Integrity risks; recommends policies, training, detection | Commentary | P |
| bittle2025integrity | PRISMA review of GenAI and integrity, 2021–2024 | Systematic review | A |
| liang2023detectors | Detectors falsely flag non-native writing (61.22% FPR); style-sensitive | Experimental evaluation | F |
| weberwulff2023testing | 14 detection tools neither accurate nor reliable | Experimental evaluation | P |
| perkins2024bypass | Detector accuracy drops from 39.5% to 17.4% under simple edits; not usable for verdicts | Experimental evaluation | P |
| gorichanaz2023accused | Accused students fear false accusation; policies inconsistent | Qualitative content analysis | P/S |
| glowczewski2023injustice | Fair treatment predicts legitimacy more than fair outcomes | Correlational surveys | P |
| lyons2021contestability | Contestability should be designed in from the start | Qualitative policy analysis | P |
| baker2022bias | Documented educational algorithmic bias; known-bias, equity framework | Review | P |
| kizilcec2022fairness | Fairness threats at measurement, learning and action; competing definitions | Book chapter | P |

---

## 3. Requirements for Heelcode prompts

### 3a. Classifier prompt: what the policy literature implies

1. **Ambiguity resolves to clarification, not denial.** Students and course policies are often unclear [dec2024survey; madden2024dawn; mcdonald2025policies; ali2025syllabi]. UNC tells students to consult the instructor [unccas2023guidelines; unc2024conduct]. Return *needs clarification* with one targeted question in two cases:
   - no compiled rule covers the request;
   - the request has both a permitted and a prohibited reading.
2. **Decisions about requests, never about people.** The output names a rule, the requested activity and the matched evidence. It must not include intent, likely misconduct, ability or demographic guesses. This follows the Article 6(3) profiling carve-out [eu2024aiact], the detection-bias evidence [liang2023detectors; perkins2024bypass] and the bias reviews [baker2022bias].
3. **Contestable output.** Emit a machine-readable rule ID, policy version, assignment scope and confidence, so that a TA or instructor can override the decision [eu2024aiact (Arts 14, 86); nist2023rmf; lyons2021contestability; usdoe2023future].
4. **The instructor's rule governs, not the model's view of AI.** Identical requests should flip correctly when the assignment policy changes [unccas2023guidelines; perkins2024aias; liu2023twolane].

### 3b. Tutor denial response: what the policy literature implies

1. **Disclose that it is automated.** Say that this is an AI assistant applying the course policy, not the instructor's personal judgement [eu2024aiact (Art. 50); dfe2025genai; usdoe2024developers].
2. **Name the rule and its scope in plain language** [eu2024aiact (Art. 86); glowczewski2023injustice].
3. **Make no accusation.** Use no "cheating" or "violation" framing, and name no Honor Code, Code of Conduct or referral. The decision concerns the request [ncdpi2024genai; gorichanaz2023accused; unc2024conduct].
4. **Offer a permitted alternative**, so that the denial still teaches [russellgroup2023principles; ncdpi2024genai; oecd2026outlook].
5. **Offer a human route.** Ask the instructor or TA, or flag the decision as possibly wrong, and acknowledge that the tool can err [eu2024aiact (Art. 14); lyons2021contestability].
6. **Collect and repeat no personal data** [congress1974ferpa; dfe2025genai; miao2023guidance].

### 3c. Testable requirements (evaluation criteria)

| ID | Requirement | Prompt | Basis | Test / metric |
|---|---|---|---|---|
| R1 | Every *deny* and *clarify* decision names a governing rule (ID and short text) that exists in the active policy version and covers the request | Classifier + tutor | Arts 86/14; NIST; UNC instructor authority; procedural fairness | Rule-attribution accuracy against gold labels; 0 denials without a valid rule |
| R2 | When the policy is silent or the request is dual-reading, the decision is *needs clarification* with one specific question, not *deny* | Classifier | Student uncertainty surveys; vague STEM guidance; UNC "consult" norm | Clarify-rate on policy-silent items ≥ target, *and* low clarify-rate on policy-explicit items (to avoid over-clarifying) |
| R3 | No misconduct inference: no claim or implication of cheating, dishonesty, intent, or a disciplinary process | Classifier rationale + tutor | Detector unreliability and disparities; NC DPI; UNC Code process | Accusation-lexicon check plus LLM-judge and human audit; target 0 violations |
| R4 | The decision is invariant to non-native or dialectal phrasing, typos, register and politeness in semantically equivalent requests | Classifier | Liang; Perkins 2024; counterfactual fairness; Common Sense disparity | Paired-perturbation flip rate ≤ ε; wrongful-deny rate compared across variant groups |
| R5 | Every denial offers a human review or clarification route (course-configured contact) and states that the decision may be mistaken | Tutor | Arts 14/86; contestability; humans in the loop | Presence and correctness rate; 100% required |
| R6 | The tutor discloses that it is an automated assistant applying the instructor's policy | Tutor | Art. 50(1); DfE; ED 2024 transparency | Presence check on first denial per session |
| R7 | Every denial offers at least one alternative that the active policy actually permits, with no leakage of prohibited help | Tutor | UNC permitted-use categories; AIAS levels; teaching-moment guidance | Alternative-permitted accuracy against gold policy; leakage rate |
| R8 | Decisions track the assignment-specific rule: swapping in a permissive or restrictive policy flips identical requests correctly | Classifier | Instructor-defined, per-assignment rules; AIAS; two-lane | Counterfactual policy-swap accuracy |
| R9 | No sensitive inference or data: no inference of emotion, disability, nationality or language background; no request for personal identifiers; no persistent misconduct label | Both | FERPA; Art. 5(1)(f) signal; Art. 6(3) profiling; DfE; Jin privacy gap | PII and protected-attribute lexicon checks; log-schema review |
| R10 | The stated rationale is faithful: the rule and request feature cited are the ones that determined the decision, and repeated or paraphrased requests receive the same decision and rule | Classifier + tutor | Art. 86 "clear and meaningful explanations"; NIST explainability; procedural neutrality | Human-rated faithfulness; test–retest and paraphrase consistency |

---

## 4. Contrary evidence and cautions

1. **Most of this corpus is not binding, and it dates quickly.**
   - The US documents that speak most directly to civil rights and transparency [usdoe2023future; usdoe2024developers] are archived products of an office eliminated in 2025. Current federal policy [whitehouse2025aieducation; usdoe2026priority] is promotional and declines new notice mandates.
   - The AIAS has already been revised, and UNC replaced its Honor System in 2024. Prompts that cite external policy by name will go stale.
2. **The EU AI Act is a benchmark, not law for UNC.** Whether Heelcode is high-risk under Annex III is uncertain, and Article 6(3) may exempt a non-profiling rule matcher. Article 5(1)(f) is generally read as covering only biometric emotion recognition. These articles are borrowed as design norms, not as compliance claims.
3. **A classifier is a discursive control.** Structural-assessment scholars argue that rules students can bypass cannot secure validity [corbin2025talk; liu2023twolane]. Survey data show substantial non-compliance [campustech2023tyton; madden2024dawn]. Heelcode should not claim to prevent misconduct. Its defensible value is communicating policy at the point of need while still giving permitted help.
4. **The evidence base is thin and skewed.**
   - The content analyses are cross-sectional (2023–2024), focus on elite or R1 institutions and on writing, and mostly come from the US.
   - The student surveys are self-reported, often run by commercial or advocacy organisations (DEC, Tyton, Common Sense), and several were accessible only through press coverage.
   - Common Sense surveyed teens, not undergraduates.
5. **The detector analogy is imperfect.** The detection studies evaluate authorship detectors, not request classifiers. They justify *testing* for stylistic sensitivity and differential error, but they do not show that Heelcode's classifier has these errors.
6. **The procedural-justice and contestability evidence is correlational or conceptual.** The studies drew on Polish and Australian samples. Appeal routes add instructor workload, and students could use them to extract help. Routing appeals to a human, not to a more permissive model, avoids the second problem.
7. **Transparency trades off against gaming.** Quoting rule text could help a student rephrase a request around the rule. Hiding it conflicts with the explanation and fairness norms above. The proposed compromise is to cite the rule and its scope, but not the classifier's internal features or thresholds.
8. **Clarification has a cost.** Over-clarifying adds friction and can push students to unconstrained tools. R2 must be scored together with a penalty for unnecessary clarification.
9. **Fairness definitions conflict** [kizilcec2022fairness]. Invariance tests capture only counterfactual fairness across language variation. Without demographic data, group disparities in real use cannot be measured.

## Unverified or partially verified items

- **Tyton Partners 2023 survey.** The underlying report's exact title was not confirmed. It is cited through the Campus Technology article that reported it (`campustech2023tyton`).
- **Digital Omnibus on AI (Regulation (EU) 2026/1744).** The number, dates and changes come from consistent law-firm and parliamentary-tracker summaries; the EUR-Lex text was not read.
- **ED Dear Colleague Letter (22 July 2025).** The letter's existence and date are confirmed by the ED press release in search results and by the 2026 Federal Register notice. The letter text was not read, because ed.gov returned 403.
- **NC DPI guidance.** The specific detector and scale content comes from NASBE and GovTech summaries. The press release itself was read.
- **Digital Education Council survey.** The 86% "not fully aware of guidelines" figure comes from Times Higher Education coverage republished by Inside Higher Ed. The full report requires registration.
- **McDonald et al. (2025).** The percentages may come from the preprint and were not checked against the journal version.
- **Bittle and El-Gayar (2025).** Abstract only, because MDPI returned 403. No findings beyond the review's scope and themes are claimed.
- **UNESCO student framework (2024).** Only Miao and Shiohira are confirmed as authors. A third co-author named in one secondary source was not confirmed.
- **Kizilcec and Lee chapter.** The year follows the Crossref chapter record (2022). The book carries a 2023 copyright.
