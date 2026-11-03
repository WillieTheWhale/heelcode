# Audit of all 39 sources in the prior AI-in-CS review

Audit date: 8 October 2026. Input: the bibliography and profiles in the 25 September 2026 review stored under `/Users/williamkeffer/.codex/visualizations/2026/09/25/01a0d6bb-67b2-7112-9978-57e04a50ec3f/heelcode-ai-literature-review/`.

All 39 identifiers were checked: 33 DOI records against publisher-deposited Crossref metadata, 4 arXiv primary records, and 2 official curriculum/task-force pages. Every reference exists and matches its stated work. This is a bibliographic and claim-boundary audit, not a claim that every full paper was re-read. The machine-readable record contains exact current publisher authors, titles, venues, dates, and primary URLs. Numerical details taken from the prior review are labeled as inherited when full methods were not independently rechecked on this pass.

## Corrections and scope controls

- Add Gregorio Ponti to Kestin 2025; the prior reference omitted him. Retain full compound author names in Ariza 2025. Check Hou publisher order and spelling (Sophia Mettille; Owen Man before Zhuo Li) versus the arXiv version.
- Sheese help-seeking is ACE 2024, DOI 10.1145/3636243.3636249, pages 49–57. Liffiton CodeHelp is Koli Calling 2023, DOI 10.1145/3631802.3631830, despite a 6 February 2024 online registry date.
- Bassner belongs to volume 10, June 2026, although its DOI contains 2025. Kumar's publisher abstract was available online on 11 September 2026, with volume 11, December 2026 issue metadata; the source exists and is usable as an abstract-level source.
- **Bassner, PyTutor, and Kumar remain abstract-only** in this workspace audit. A publisher search crawl or university abstract does not establish verified full methods. None should anchor precise effect-size, attrition, randomization, or protocol claims beyond those abstracts.
- “No significant difference” is not equivalence or evidence that all forms of AI are harmless. Assisted grades, static code quality, satisfaction, and usage do not establish learning. Reviews overlap, and their study counts must not be summed as independent replications.
- Guner's sample combines statistics and computer-education/ed-tech students and sequential tasks; avoid describing it as a randomized CS-major trial. Sun's publisher methods contain an impossible 2020/ChatGPT timeline and inconsistent demographics; flag reporting quality and use cautiously.
- No study in these 39 establishes the best wording for a rejected prompt, an optimal repeat-denial schedule, a prompt-frequency threshold for gaming, or a causal learning advantage of a universal Socratic refusal. Those remain design hypotheses to test using wider learning-science evidence.

## Evidence groups

The list separates model capability and classification, authentic help-seeking/deployment, student outcome studies, adjacent domains, reviews, and institutional guidance. A technical classifier can identify requested assistance; it does not infer mastery or misconduct. Observational prompt histories support context-sensitive help-seeking models, not automatic punishment for persistence. Classroom evidence is most useful for identifying what to measure after assistance is removed.

## Source-by-source audit

### 1. `ahmed2025` — Feasibility Study of Augmenting Teaching Assistants with AI for CS1 Programming Feedback

Umair Z. Ahmed, Shubham Sahai, Ben Leong, Amey Karkare (2025). *Proceedings of the 56th ACM Technical Symposium on Computer Science Education V. 1*. DOI: [10.1145/3641554.3701972](https://doi.org/10.1145/3641554.3701972).

**Dates:** published: 2025-02-12; published online: 2025-02-18; published print: 2025-02-12; created: 2025-02-20. **Group:** Direct CS1 evidence.

**Design:** Randomized intervention in one graded CS1 lab with 185 undergraduates; direct versus Socratic AI feedback on Q1, human versus AI-augmented TA feedback on Q2. Only 23 help-seekers in each Q1 style arm.

**Bounded claim:** No significant Q1 completion-rate difference between default/direct and Socratic feedback among help-seekers (p=0.85). Hybrid TA feedback had mixed results and retained AI mistakes; authors distinguish performance from learning.

**Limits:** No no-treatment control or all conditions on both questions RCT; two lab problems; help-seeker groups small; completion/time do not directly measure learning gains; no retention measure.

**Access:** Author NUS PDF successfully downloaded and full relevant methods/results/limitations inspected. DOI and conference abstract verified.

**Correction:** Call this a randomized intervention, not a full no-treatment RCT: authors explicitly say fairness prevented a control group. Style comparison uses 23 students per arm, not all 185.

**Primary verification:** [source 1](https://doi.org/10.1145/3641554.3701972), [source 2](https://sigcse2025.sigcse.org/details/sigcse-ts-2025-Papers/87/Feasibility-Study-of-Augmenting-Teaching-Assistants-with-AI-for-CS1-Teaching), [source 3](https://www.comp.nus.edu.sg/~bleong/publications/sigcse25-AI-augmented%20TAs.pdf); [metadata](https://api.crossref.org/works/10.1145/3641554.3701972).

### 2. `ariza2025` — Generative AI in Engineering and Computing Education: A Scoping Review of Empirical Studies and Educational Practices

Jonathan Álvarez Ariza, Milena Benitez Restrepo, Carola Hernández Hernández (2025). *IEEE Access*. DOI: [10.1109/ACCESS.2025.3541424](https://doi.org/10.1109/ACCESS.2025.3541424).

**Dates:** published: 2025; published print: 2025; created: 2025-02-13; publisher publication: 2025-02-13. **Group:** Review/map.

**Design:** Scoping review of 146 engineering/computing studies from Scopus, WoS, ERIC, spanning K–12 to tertiary education.

**Bounded claim:** Maps models, teaching practices, literacy, and outcomes; supports differentiated instructional design rather than a uniform AI policy.

**Limits:** Heterogeneous populations, instruments, interventions, and study quality; not a pooled causal effect; includes overlapping primary studies.

**Access:** IEEE publisher abstract inspected; metadata verified.

**Correction:** Prior bibliography abbreviated/mis-parsed compound family names. Crossref names: Jonathan Álvarez Ariza; Milena Benitez Restrepo; Carola Hernández Hernández.

**Primary verification:** [source 1](https://doi.org/10.1109/ACCESS.2025.3541424), [source 2](https://ieeexplore.ieee.org/document/10883995/); [metadata](https://api.crossref.org/works/10.1109/ACCESS.2025.3541424).

### 3. `bassner2026` — Less stress, better scores, same learning: The dissociation of performance and learning in AI-supported programming education

Patrick Bassner, Ben Lenk-Ostendorf, Ramona Beinstingel, Tobias Wasner, Stephan Krusche (2026). *Computers and Education: Artificial Intelligence*. DOI: [10.1016/j.caeai.2025.100537](https://doi.org/10.1016/j.caeai.2025.100537).

**Dates:** published: 2026-06; published print: 2026-06; created: 2025-12-24. **Group:** Direct CS1 evidence.

**Design:** Three-arm randomized CS1 trial, N=275; 90-minute concurrency exercise; Iris hint tutor, unrestricted ChatGPT, conventional-web control.

**Bounded claim:** AI arms scored higher on assisted exercise and reported lower frustration; neither showed greater immediate knowledge gains or code comprehension. Only Iris increased intrinsic motivation.

**Limits:** Abstract-level audit; one short task; null differences do not establish equivalence; no delayed retention estimate; not a refusal-message experiment.

**Access:** ABSTRACT ONLY: official TUM author record and publisher metadata; full text blocked.

**Correction:** Volume 10 June 2026; DOI contains 2025 but citation year 2026 is correct. Same-learning title does not imply equivalence test.

**Primary verification:** [source 1](https://doi.org/10.1016/j.caeai.2025.100537), [source 2](https://portal.fis.tum.de/en/publications/less-stress-better-scores-same-learning-the-dissociation-of-perfo/), [source 3](https://www.sciencedirect.com/science/article/pii/S2666920X25001778); [metadata](https://api.crossref.org/works/10.1016/j.caeai.2025.100537).

### 4. `bastani2025` — Generative AI without guardrails can harm learning: Evidence from high school mathematics

Hamsa Bastani, Osbert Bastani, Alp Sungu, Haosen Ge, Özge Kabakcı, Rei Mariman (2025). *Proceedings of the National Academy of Sciences*. DOI: [10.1073/pnas.2422633122](https://doi.org/10.1073/pnas.2422633122).

**Dates:** published: 2025-06-25; published online: 2025-06-25; published print: 2025-07; created: 2025-06-25. **Group:** Adjacent transfer.

**Design:** Randomized high-school mathematics field experiment, nearly 1,000 students; GPT Base, teacher-grounded GPT Tutor, no-AI control.

**Bounded claim:** Assisted practice performance improved; removing AI revealed a 17% relative grade reduction for unrestricted GPT Base, largely mitigated by safeguarded GPT Tutor.

**Limits:** Math/high-school transfer, not undergraduate CS; intervention bundled safeguards, teacher grounding, hinting; avoiding observed harm is not proof of superior learning.

**Access:** Primary journal deposited abstract checked; full-text analysis delegated to parent.

**Primary verification:** [source 1](https://doi.org/10.1073/pnas.2422633122); [metadata](https://api.crossref.org/works/10.1073/pnas.2422633122).

### 5. `beardsley2025` — A learning agreement for generative AI use in university courses: A pilot study

Marc Beardsley, Patricia Santos, Ishari Amarasinghe, Emily Theophilou, Milica Vujovic, Davinia Hernández-Leo (2025). *Innovations in Education and Teaching International*. DOI: [10.1080/14703297.2025.2535444](https://doi.org/10.1080/14703297.2025.2535444).

**Dates:** published: 2025-07-21; published online: 2025-07-21; published print: 2025-09-03; created: 2025-07-21. **Group:** Policy implementation.

**Design:** Pilot course learning agreement in first-year engineering; 82 students over eight weeks; survey and assignment-artifact analysis.

**Bounded claim:** Students accepted learning agreements but did not consistently enact disclosure/reflection commitments in submitted work.

**Limits:** Single pilot, no counterfactual; self-report and group artifacts; acceptance is not compliance and neither is independent learning.

**Access:** Institutional bibliographic record and author TechRxiv abstract inspected; detailed N/adherence inherited from prior review.

**Primary verification:** [source 1](https://doi.org/10.1080/14703297.2025.2535444), [source 2](https://repositum.tuwien.at/handle/20.500.12708/222703), [source 3](https://doi.org/10.36227/techrxiv.171078030.08340862/v1); [metadata](https://api.crossref.org/works/10.1080/14703297.2025.2535444).

### 6. `becker2023` — Programming Is Hard - Or at Least It Used to Be: Educational Opportunities and Challenges of AI Code Generation

Brett A. Becker, Paul Denny, James Finnie-Ansley, Andrew Luxton-Reilly, James Prather, Eddie Antonio Santos (2023). *Proceedings of the 54th ACM Technical Symposium on Computer Science Education V. 1*. DOI: [10.1145/3545945.3569759](https://doi.org/10.1145/3545945.3569759).

**Dates:** published: 2023-03-02; published online: 2023-03-03; published print: 2023-03-02; created: 2023-03-03. **Group:** Conceptual agenda.

**Design:** Position paper on AI code-generation opportunities and challenges in introductory programming.

**Bounded claim:** Argues for deliberate curricular and assessment adaptation as AI code generation becomes accessible.

**Limits:** No policy comparison or student learning experiment; model examples are dated.

**Access:** Author arXiv abstract inspected; ACM DOI metadata verified.

**Primary verification:** [source 1](https://doi.org/10.1145/3545945.3569759), [source 2](https://arxiv.org/abs/2212.01020); [metadata](https://api.crossref.org/works/10.1145/3545945.3569759).

### 7. `cs2023` — Computer Science Curricula 2023: Curriculum Guidelines for Undergraduate Degree Programs in Computer Science

ACM/IEEE-CS/AAAI Joint Task Force (2024). *ACM/IEEE-CS/AAAI curriculum report*. [Official source](https://csed.acm.org/final-report/).

**Dates:** publication: 2024. **Group:** Curriculum guidance.

**Design:** Joint ACM/IEEE-CS/AAAI undergraduate CS curriculum report.

**Bounded claim:** Provides authoritative curricular objectives and guidance for adapting pedagogy and assessment to GenAI.

**Limits:** Consensus/guidance, not an efficacy study; curriculum alignment does not validate a refusal strategy.

**Access:** Official report landing page accessible; final report linked.

**Primary verification:** [source 1](https://csed.acm.org/final-report/); [metadata](https://csed.acm.org/final-report/).

### 8. `denny2024` — Computing Education in the Era of Generative AI

Paul Denny, James Prather, Brett A. Becker, James Finnie-Ansley, Arto Hellas, Juho Leinonen, Andrew Luxton-Reilly, Brent N. Reeves, Eddie Antonio Santos, Sami Sarsa (2024). *Communications of the ACM*. DOI: [10.1145/3624720](https://doi.org/10.1145/3624720).

**Dates:** published: 2024-01-25; published online: 2024-01-25; published print: 2024-02; created: 2024-01-18. **Group:** Conceptual synthesis.

**Design:** Computing-education synthesis/agenda emphasizing introductory programming and model capability.

**Bounded claim:** Frames teaching, assessment, generated resources, and opportunities as distinct design questions.

**Limits:** Not a trial of student-facing refusals or a causal policy comparison; older capability examples require refresh.

**Access:** ACM abstract/history and author arXiv abstract inspected; corrected Version of Record exists.

**Correction:** Publisher notes minor non-substantive corrected Version of Record published 5 Apr 2024. Crossref publication 25 Jan; publisher history online-first 18 Jan 2024.

**Primary verification:** [source 1](https://doi.org/10.1145/3624720), [source 2](https://arxiv.org/abs/2306.02608); [metadata](https://api.crossref.org/works/10.1145/3624720).

### 9. `finnie2022` — The Robots Are Coming: Exploring the Implications of OpenAI Codex on Introductory Programming

James Finnie-Ansley, Paul Denny, Brett A. Becker, Andrew Luxton-Reilly, James Prather (2022). *Proceedings of the 24th Australasian Computing Education Conference*. DOI: [10.1145/3511861.3511863](https://doi.org/10.1145/3511861.3511863).

**Dates:** published: 2022-02-14; published online: 2022-02-14; published print: 2022-02-14; created: 2022-02-09. **Group:** Model capability.

**Design:** Codex evaluated on authentic introductory programming problems.

**Bounded claim:** Early evidence that ordinary assignment artifacts can be generated successfully and do not by themselves certify student authorship or mastery.

**Limits:** Model benchmark, not student learning; Codex-era success/errors cannot fix present boundaries.

**Access:** Crossref publisher metadata verified; learning-outcome claim explicitly excluded; prior review capability profile retained.

**Primary verification:** [source 1](https://doi.org/10.1145/3511861.3511863); [metadata](https://api.crossref.org/works/10.1145/3511861.3511863).

### 10. `gordon2026` — ACM Task Force on Generative AI and Programming Assessment: Final Report

Stephen Gordon, Paul Denny, Hieke Keuning, Natalie Kiesler, Amruth N. Kumar, Vive Kumar, Juho Leinonen, James Prather (2026). *ACM task-force report*. [Official source](https://acm-education-genai-task-force.github.io/ACM_Taskforce_GenAI_Report_16Feb26.pdf).

**Dates:** report version: 2026-02-16. **Group:** Policy/practice survey.

**Design:** ACM task-force report; 763 responses overall; variable question denominators; policy item N=712.

**Bounded claim:** 320/712 (45%) reported institutional/departmental policy, 115/712 unsure. Documents policy and assessment adaptations plus practical examples.

**Limits:** Volunteer self-report; uneven denominators; collected practices are not causal evidence of effectiveness. Open response themes used AI with manual validation.

**Access:** Official task-force PDF full text inspected.

**Primary verification:** [source 1](https://acm-education-genai-task-force.github.io/ACM_Taskforce_GenAI_Report_16Feb26.pdf); [metadata](https://acm-education-genai-task-force.github.io/ACM_Taskforce_GenAI_Report_16Feb26.pdf).

### 11. `guner2025` — AI in the classroom: Exploring students’ interaction with ChatGPT in programming learning

Hacer Güner, Erkan Er (2025). *Education and Information Technologies*. DOI: [10.1007/s10639-025-13337-7](https://doi.org/10.1007/s10639-025-13337-7).

**Dates:** published: 2025-01-15; published online: 2025-01-15; published print: 2025-06; created: 2025-01-15. **Group:** Direct programming interaction.

**Design:** Mixed-method sequential interventions in Python; N=158 analytic sample, statistics and computer-education/ed-tech students; three sessions with different tasks.

**Bounded claim:** Guidance changed interaction-profile distribution; profiles differed in subsequent unaided quiz performance. Shows teacher guidance can change observable help-seeking practices.

**Limits:** No concurrent randomized counterfactual; task, semester time, and intervention co-vary; profiles correlate with prior ability; not proof that prompt style causes learning.

**Access:** Springer publisher full text inspected.

**Primary verification:** [source 1](https://doi.org/10.1007/s10639-025-13337-7), [source 2](https://link.springer.com/article/10.1007/s10639-025-13337-7); [metadata](https://api.crossref.org/works/10.1007/s10639-025-13337-7).

### 12. `haindl2024` — Does ChatGPT Help Novice Programmers Write Better Code? Results From Static Code Analysis

Philipp Haindl, Gerald Weinberger (2024). *IEEE Access*. DOI: [10.1109/ACCESS.2024.3445432](https://doi.org/10.1109/ACCESS.2024.3445432).

**Dates:** published: 2024; published print: 2024; created: 2024-08-19. **Group:** Artifact quality.

**Design:** Nonrandom consecutive Java cohorts: control 2022 N=16; 2023 ChatGPT-permitted cohort N=22; static analysis of submitted exercises.

**Bounded claim:** AI-permitted cohort had fewer convention violations and lower cyclomatic/cognitive complexity measures.

**Limits:** Static code complexity is not measured student cognitive skill; cohort/year confounding, optional use, no unaided retention; cleaner artifacts may reflect delegation.

**Access:** Publisher metadata verified; authors' preprint full text inspected (not the final version).

**Primary verification:** [source 1](https://doi.org/10.1109/ACCESS.2024.3445432), [source 2](https://www.preprints.org/manuscript/202406.1151/v1), [source 3](https://ieeexplore.ieee.org/document/10638538/); [metadata](https://api.crossref.org/works/10.1109/ACCESS.2024.3445432).

### 13. `hou2024` — The Effects of Generative AI on Computing Students’ Help-Seeking Preferences

Irene Hou, Sophia Mettille, Owen Man, Zhuo Li, Cynthia Zastudil, Stephen MacNeil (2024). *Proceedings of the 26th Australasian Computing Education Conference*. DOI: [10.1145/3636243.3636248](https://doi.org/10.1145/3636243.3636248).

**Dates:** published: 2024-01-29; published online: 2024-01-29; published print: 2024-01-29; created: 2024-01-02. **Group:** Help-seeking.

**Design:** Exploratory computing-student survey N=47 and interviews N=8.

**Bounded claim:** AI was convenient and low-pressure but had not replaced other help channels; source choices remained contextual.

**Limits:** Self-report, small convenience sample; no causal learning effect; frequency is not a diagnosis of misconduct.

**Access:** Author arXiv abstract inspected; ACM metadata verified.

**Correction:** Crossref author spelling/order: Sophia Mettille (double t), Owen Man before Zhuo Li. Author arXiv lists Li before Man; use publisher order in final published citation.

**Primary verification:** [source 1](https://doi.org/10.1145/3636243.3636248), [source 2](https://arxiv.org/abs/2401.02262); [metadata](https://api.crossref.org/works/10.1145/3636243.3636248).

### 14. `jost2024` — The Impact of Large Language Models on Programming Education and Student Learning Outcomes

Gregor Jošt, Viktor Taneski, Sašo Karakatič (2024). *Applied Sciences*. DOI: [10.3390/app14104115](https://doi.org/10.3390/app14104115).

**Dates:** published: 2024-05-13; published online: 2024-05-13; created: 2024-05-14. **Group:** Independent outcome association.

**Design:** Ten-week undergraduate React course, N=32; unrestricted self-reported AI use followed by no-LLM work.

**Bounded claim:** Heavier code-generation/debugging use correlated with lower final grades; explanatory use association weaker.

**Limits:** Nonrandom, self-reported exposure; prior difficulty may cause use; association cannot establish AI-induced harm.

**Access:** Publisher-deposited Crossref abstract inspected; MDPI full-text fetch blocked.

**Primary verification:** [source 1](https://doi.org/10.3390/app14104115); [metadata](https://api.crossref.org/works/10.3390/app14104115).

### 15. `kazemitabaar2023` — Studying the effect of AI Code Generators on Supporting Novice Learners in Introductory Programming

Majeed Kazemitabaar, Justin Chow, Carl Ka To Ma, Barbara J. Ericson, David Weintrop, Tovi Grossman (2023). *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*. DOI: [10.1145/3544548.3580919](https://doi.org/10.1145/3544548.3580919).

**Dates:** published: 2023-04-19; published online: 2023-04-19; published print: 2023-04-19; created: 2023-04-20. **Group:** Adjacent novice experiment.

**Design:** Controlled 10-session Python study with school-age novices; N=69 analyzed, ages 10–17 in prior review.

**Bounded claim:** Code-generator access improved authoring outcomes; modification and retention were examined; no significant overall retention impairment reported.

**Limits:** Population outside undergraduate core; short exposure, attrition, older Codex; null harm is not proof of durable benefit.

**Access:** ACM metadata verified; full-text synthesis delegated to parent.

**Primary verification:** [source 1](https://doi.org/10.1145/3544548.3580919); [metadata](https://api.crossref.org/works/10.1145/3544548.3580919).

### 16. `kestin2025` — AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting

Greg Kestin, Kelly Miller, Anna Klales, Timothy Milbourne, Gregorio Ponti (2025). *Scientific Reports*. DOI: [10.1038/s41598-025-97652-6](https://doi.org/10.1038/s41598-025-97652-6).

**Dates:** published: 2025-06-03; published online: 2025-06-03; created: 2025-06-25. **Group:** Adjacent instruction RCT.

**Design:** Randomized crossover in college physics; course N=194; two lessons; AI tutor at home versus active class; 316 combined usable lesson observations.

**Bounded claim:** Research-grounded tutor produced higher immediate quiz performance and lower median time; a designed instructional package can support learning.

**Limits:** Physics transfer; two immediate lessons, no delayed retention; treatment also changes pacing/location; not an unrestricted chatbot or isolated refusal effect.

**Access:** Published full text inspected through PMC; author list corrected to include Gregorio Ponti.

**Correction:** Prior bibliography omitted fifth author, Gregorio Ponti; add him.

**Primary verification:** [source 1](https://doi.org/10.1038/s41598-025-97652-6), [source 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/); [metadata](https://api.crossref.org/works/10.1038/s41598-025-97652-6).

### 17. `kohen2025` — Integrating Generative AI into Programming Education: Student Perceptions and the Challenge of Correcting AI Errors

Dan Kohen-Vacs, Maya Usher, Marc Jansen (2025). *International Journal of Artificial Intelligence in Education*. DOI: [10.1007/s40593-025-00496-4](https://doi.org/10.1007/s40593-025-00496-4).

**Dates:** published: 2025-12; published print: 2025-12; created: 2025-07-15. **Group:** Direct programming assessment.

**Design:** Two undergraduate studies: perceptions and repeated exam-task comparisons involving correction of LLM code.

**Bounded claim:** Most exam terms showed lower scores correcting LLM errors than conventional instructor tasks; winter 2022/23 comparisons did not differ significantly.

**Limits:** Tasks are not experimentally matched pure manipulations; scoring/task difficulty may differ; mixed terms; no causal course-long integration claim.

**Access:** Springer publisher full text inspected.

**Primary verification:** [source 1](https://doi.org/10.1007/s40593-025-00496-4), [source 2](https://link.springer.com/article/10.1007/s40593-025-00496-4); [metadata](https://api.crossref.org/works/10.1007/s40593-025-00496-4).

### 18. `lau2023` — From "Ban It Till We Understand It" to "Resistance is Futile": How University Programming Instructors Plan to Adapt as More Students Use AI Code Generation and Explanation Tools such as ChatGPT and GitHub Copilot

Sam Lau, Philip Guo (2023). *Proceedings of the 2023 ACM Conference on International Computing Education Research V.1*. DOI: [10.1145/3568813.3600138](https://doi.org/10.1145/3568813.3600138).

**Dates:** published: 2023-08-07; published online: 2023-09-10; published print: 2023-08-07; created: 2023-09-10. **Group:** Instructor perspectives.

**Design:** Semi-structured interviews with 20 university programming instructors in 10 countries.

**Bounded claim:** Documents bans, adaptation, disclosure, and assessment plans; instructors vary in what cognitive work they want students to retain.

**Limits:** 2023 intentions/perceptions; no implementation learning effects; qualitative sample is not policy-prevalence estimate.

**Access:** Author university PDF located/accessed; ACM DOI metadata verified.

**Primary verification:** [source 1](https://doi.org/10.1145/3568813.3600138), [source 2](https://pg.ucsd.edu/publications/cs-instructors-adapting-to-chatgpt-copilot-ai-tools_ICER-2023.pdf); [metadata](https://api.crossref.org/works/10.1145/3568813.3600138).

### 19. `lepp2026` — Revisiting the Performance of Generative Artificial Intelligence on Introductory Object-Oriented Programming Assessments: Insights from 2026

Marina Lepp, Joosep Kaimre (2026). *arXiv preprint*. DOI: [10.48550/arXiv.2608.16318](https://arxiv.org/abs/2608.16318).

**Dates:** submitted: 2026-08-17; version: v1. **Group:** Model capability preprint.

**Design:** Five current GenAI systems tested on introductory university OOP assessments against historical student results.

**Bounded claim:** All evaluated systems exceeded mean historical student scores; occasional noncompilation, advanced-OOP and visual-item errors remained.

**Limits:** Preprint benchmark; historical comparator; no human learning intervention; unsolved tasks may disappear with model changes.

**Access:** arXiv primary abstract inspected; submitted 17 Aug 2026, v1.

**Primary verification:** [source 1](https://arxiv.org/abs/2608.16318); [metadata](https://arxiv.org/abs/2608.16318).

### 20. `liffiton2023` — CodeHelp: Using Large Language Models with Guardrails for Scalable Support in Programming Classes

Mark Liffiton, Brad E Sheese, Jaromir Savelka, Paul Denny (2023). *Proceedings of the 23rd Koli Calling International Conference on Computing Education Research*. DOI: [10.1145/3631802.3631830](https://doi.org/10.1145/3631802.3631830).

**Dates:** published: 2023-11-13; published online: 2024-02-06; published print: 2023-11-13; created: 2024-02-06. **Group:** Constrained tutor system.

**Design:** CodeHelp design and authentic programming-class deployment with solution-withholding guardrails.

**Bounded claim:** Demonstrates scalable permitted help can be operationalized in a course; guardrails and integration are system properties.

**Limits:** Deployment/feasibility is not causal proof of learning; solution restrictions may be bypassable; fixed Socratic tone not validated.

**Access:** ACM Crossref verified; parent inspects full text. Conference 2023; online date 2024.

**Correction:** Conference/published-print year 2023 (13 Nov); online registry date 6 Feb 2024. Cite conference 2023 rather than changing venue-year to 2024.

**Primary verification:** [source 1](https://doi.org/10.1145/3631802.3631830); [metadata](https://api.crossref.org/works/10.1145/3631802.3631830).

### 21. `liu2024` — Teaching CS50 with AI: Leveraging Generative Artificial Intelligence in Computer Science Education

Rongxin Liu, Carter Zenke, Charlie Liu, Andrew Holmes, Patrick Thornton, David J. Malan (2024). *Proceedings of the 55th ACM Technical Symposium on Computer Science Education V. 1*. DOI: [10.1145/3626252.3630938](https://doi.org/10.1145/3626252.3630938).

**Dates:** published: 2024-03-07; published online: 2024-03-07; published print: 2024-03-07; created: 2024-03-07. **Group:** Course deployment.

**Design:** CS50 deployment from summer 2023 to on-campus and online students, plus student surveys.

**Bounded claim:** Course-grounded tools offered explanations, style advice, and curricular help with positive reception.

**Limits:** Satisfaction/usefulness/adoption are not independent-learning effects; no randomized comparison; public course context differs from local lab.

**Access:** Author Harvard PDF full text accessible/inspected.

**Primary verification:** [source 1](https://doi.org/10.1145/3626252.3630938), [source 2](https://cs.harvard.edu/malan/publications/V1fp0567-liu.pdf); [metadata](https://api.crossref.org/works/10.1145/3626252.3630938).

### 22. `liu2025` — Improving AI in CS50: Leveraging Human Feedback for Better Learning

Rongxin Liu, Julianna Zhao, Benjamin Xu, Christopher Perez, Yuliia Zhukovets, David J. Malan (2025). *Proceedings of the 56th ACM Technical Symposium on Computer Science Education V. 1*. DOI: [10.1145/3641554.3701945](https://doi.org/10.1145/3641554.3701945).

**Dates:** published: 2025-02-12; published online: 2025-02-18; published print: 2025-02-12; created: 2025-02-20. **Group:** Tutor evaluation.

**Design:** Human-in-loop evaluation and refinement of CS50 Duck; 29 TF evaluators, 24 completing 50 comparisons; 1,309 comparisons in one evaluation.

**Bounded claim:** Finds pedagogical alignment failure including near-solutions and evasive help; human feedback/few-shot/fine-tuning improve response alignment judgments.

**Limits:** Tutor-response quality/preferences, not experimentally measured student learning; synthetic/curated evaluation differs from live conversations; model grading requires calibration.

**Access:** Author Harvard PDF full text inspected.

**Primary verification:** [source 1](https://doi.org/10.1145/3641554.3701945), [source 2](https://cs.harvard.edu/malan/publications/fp0627-liu.pdf); [metadata](https://api.crossref.org/works/10.1145/3641554.3701945).

### 23. `lyu2024` — Evaluating the Effectiveness of LLMs in Introductory Computer Science Education: A Semester-Long Field Study

Wenhan Lyu, Yimeng Wang, Tingting (Rachel) Chung, Yifan Sun, Yixuan Zhang (2024). *Proceedings of the Eleventh ACM Conference on Learning @ Scale*. DOI: [10.1145/3657604.3662036](https://doi.org/10.1145/3657604.3662036).

**Dates:** published: 2024-07-09; published online: 2024-07-15; published print: 2024-07-09; created: 2024-07-15. **Group:** Direct field comparison.

**Design:** Semester-long CodeTutor between-subject field study; 50 participants; nonrandom balanced assignment, 42 in final-score comparison per prior review.

**Bounded claim:** Tutor group had higher final scores; students became less accepting of suggestions and preferred traditional TA support more over time.

**Limits:** Single course; selection/outside-help confounding; attrition; critical-thinking concerns; final-grade association is not definitive causal transfer.

**Access:** Author arXiv abstract inspected; full methods details inherited from prior full-text review.

**Primary verification:** [source 1](https://doi.org/10.1145/3657604.3662036), [source 2](https://arxiv.org/abs/2404.13414); [metadata](https://api.crossref.org/works/10.1145/3657604.3662036).

### 24. `ma2024hypo` — How to Teach Programming in the AI Era? Using LLMs as a Teachable Agent for Debugging

Qianou Ma, Hua Shen, Kenneth Koedinger, Sherry Tongshuang Wu (2024). *Lecture Notes in Computer Science; Artificial Intelligence in Education*. DOI: [10.1007/978-3-031-64302-6_19](https://doi.org/10.1007/978-3-031-64302-6_19).

**Dates:** published: 2024; published online: 2024-07-02; published print: 2024; created: 2024-07-01. **Group:** Target-skill practice.

**Design:** HypoCompass debugging system; 19-novice pre/post evaluation; student acts as TA to buggy AI agents.

**Bounded claim:** Reported 12% pre/post debugging-score improvement and 14% lower completion time; AI handles adjacent code tasks while student builds/tests hypotheses.

**Limits:** No concurrent untreated comparison; small lab study, practice effects possible; no long-term transfer. Instruction package is not an isolated policy decision.

**Access:** Author arXiv full-text HTML inspected, related AIED DOI verified.

**Correction:** Crossref publisher pages 265–279; arXiv journal-reference field has placeholder pp. 1–16. Prefer published pages.

**Primary verification:** [source 1](https://doi.org/10.1007/978-3-031-64302-6_19), [source 2](https://arxiv.org/abs/2310.05292), [source 3](https://arxiv.org/html/2310.05292v5); [metadata](https://api.crossref.org/works/10.1007/978-3-031-64302-6_19).

### 25. `ma2026` — Three Years with Classroom AI in Introductory Programming: Shifts in Student Awareness, Interaction, and Performance

Boxuan Ma, Huiyong Li, Gen Li, Li Chen, Cheng Tang, Atsushi Shimada, Shin'ichi Konomi (2026). *arXiv preprint*. DOI: [10.48550/arXiv.2603.22672](https://arxiv.org/abs/2603.22672).

**Dates:** submitted: 2026-03-24; version: v1. **Group:** Longitudinal cohorts preprint.

**Design:** Introductory Python course across successive 2023–2025 cohorts; questionnaires, dialogue coding, grades.

**Bounded claim:** Awareness and interaction practices shifted across cohorts; prior review reports active-use uptake 36.8% to 91.7%, no significant grade shifts.

**Limits:** Changing cohorts/models; resubmission affects grades; outside use not fully observed; no causal explanation of trends.

**Access:** arXiv primary abstract inspected; submitted 24 Mar 2026; numeric details inherited from prior review.

**Primary verification:** [source 1](https://arxiv.org/abs/2603.22672); [metadata](https://arxiv.org/abs/2603.22672).

### 26. `manorat2025` — Artificial intelligence in computer programming education: A systematic literature review

Pisut Manorat, Suppawong Tuarob, Siripen Pongpaichet (2025). *Computers and Education: Artificial Intelligence*. DOI: [10.1016/j.caeai.2025.100403](https://doi.org/10.1016/j.caeai.2025.100403).

**Dates:** published: 2025-06; published print: 2025-06; created: 2025-04-04. **Group:** Review/map.

**Design:** Systematic review 119 AI/ML programming-education studies, 2012–2024; search 9 Apr 2024.

**Bounded claim:** Maps course design, implementation, assessment/feedback, and monitoring across the teaching process.

**Limits:** Broad AI/ML, not purely GenAI; heterogeneous evaluation designs; review not an independent replication or refusal-policy test.

**Access:** Publisher-crawled selection/results and university repository abstract inspected.

**Primary verification:** [source 1](https://doi.org/10.1016/j.caeai.2025.100403), [source 2](https://www.sciencedirect.com/science/article/pii/S2666920X25000438), [source 3](https://repository.li.mahidol.ac.th/items/89a99cdb-d893-4368-9397-56aa0d54c5a5); [metadata](https://api.crossref.org/works/10.1016/j.caeai.2025.100403).

### 27. `nathaniel2025` — Literature Review on the Integration of Generative AI in Programming Education

Jemimah Nathaniel, Solomon Sunday Oyelere, Jarkko Suhonen, Matti Tedre (2025). *International Journal of Artificial Intelligence in Education*. DOI: [10.1007/s40593-025-00524-3](https://doi.org/10.1007/s40593-025-00524-3).

**Dates:** published: 2025-12; published print: 2025-12; created: 2025-11-24. **Group:** Review/map.

**Design:** Systematic review 40 studies identified through refined search plus backward tracing; coverage through Feb 2024.

**Bounded claim:** Frames foundational/higher-order skills as dependent on teaching, assessment and structured integration.

**Limits:** Overlapping heterogeneous studies, selective retrieval; recommendations not themselves effect estimates; published 2025 but evidence cutoff 2024.

**Access:** Springer publisher full text inspected; DOI verified.

**Primary verification:** [source 1](https://doi.org/10.1007/s40593-025-00524-3), [source 2](https://link.springer.com/article/10.1007/s40593-025-00524-3); [metadata](https://api.crossref.org/works/10.1007/s40593-025-00524-3).

### 28. `penney2025` — Outcomes, Perceptions, and Interaction Strategies of Novice Programmers Studying with ChatGPT

Jacob Penney, Pawan Acharya, Peter Hilbert, Priyanka Parekh, Anita Sarma, Igor Steinmacher, Marco Aurelio Gerosa (2025). *Proceedings of the 7th ACM Conference on Conversational User Interfaces*. DOI: [10.1145/3719160.3736625](https://doi.org/10.1145/3719160.3736625).

**Dates:** published: 2025-07-07; published online: 2025-07-07; published print: 2025-07-08; created: 2025-07-05. **Group:** Tutor interaction comparison.

**Design:** Short controlled lab comparison of ChatGPT and human tutor via Discord, 20 novice CS students.

**Bounded claim:** Prior review reports brief AI requests/long answers versus contextual human requests/targeted replies, plus lower social cost of basic AI questions.

**Limits:** Small lab sample; interaction patterns not a robust learning effect; outcomes should be checked in author study materials before quoting numbers.

**Access:** DOI/title/authors verified via Crossref and author publication page; detailed findings inherited from prior review, not independently full-text rechecked.

**Primary verification:** [source 1](https://doi.org/10.1145/3719160.3736625), [source 2](https://mcauley-penney.github.io/publications/); [metadata](https://api.crossref.org/works/10.1145/3719160.3736625).

### 29. `prather2024` — The Widening Gap: The Benefits and Harms of Generative AI for Novice Programmers

James Prather, Brent N Reeves, Juho Leinonen, Stephen MacNeil, Arisoa S Randrianasolo, Brett A. Becker, Bailey Kimmel, Jared Wright, Ben Briggs (2024). *Proceedings of the 2024 ACM Conference on International Computing Education Research - Volume 1*. DOI: [10.1145/3632620.3671116](https://doi.org/10.1145/3632620.3671116).

**Dates:** published: 2024-08-12; published online: 2024-08-12; published print: 2024-08-12; created: 2024-08-06. **Group:** Novice metacognition.

**Design:** 21 observed lab sessions using GenAI; observation, interviews, eye tracking.

**Bounded claim:** 20/21 completed task, but prior planning/monitoring differentiated productive use from struggling learners' illusion of competence.

**Limits:** Qualitative bounded task; no randomized no-AI comparator; cannot attribute all difficulties to AI; completion is not mastery.

**Access:** Author arXiv primary abstract inspected; ICER 2024 accepted.

**Primary verification:** [source 1](https://doi.org/10.1145/3632620.3671116), [source 2](https://arxiv.org/abs/2405.17739); [metadata](https://api.crossref.org/works/10.1145/3632620.3671116).

### 30. `review2026` — Generative AI in computing education: A systematic review and a framework for responsible integration

Arun Kumar, Thakerng Wongsirichot, Aziz Nanthaamornphong (2026). *Computers and Education: Artificial Intelligence*. DOI: [10.1016/j.caeai.2026.100677](https://doi.org/10.1016/j.caeai.2026.100677).

**Dates:** published: 2026-12; published print: 2026-12; created: 2026-09-11; available online: 2026-09-11. **Group:** Review/map.

**Design:** Systematic thematic review 72 studies 2022–2026 across 33 venues; seven-seed snowballing; quality checklist.

**Bounded claim:** Publisher abstract emphasizes completion/comprehension distinction and VIE framework: Verification, Implementation, Equity.

**Limits:** ABSTRACT ONLY; narrative thematic counts not meta-analytic effect estimates; overlapping samples/designs; framework not prospectively validated.

**Access:** ABSTRACT ONLY: publisher-crawled abstract and Crossref; full text blocked. Online 11 Sep 2026; assigned issue Dec 2026.

**Correction:** Online available 11 Sep 2026; Crossref issue date Dec 2026, vol 11, article 100677. Do not misclassify as not yet available because issue date is future.

**Primary verification:** [source 1](https://doi.org/10.1016/j.caeai.2026.100677), [source 2](https://www.sciencedirect.com/science/article/pii/S2666920X26001396); [metadata](https://api.crossref.org/works/10.1016/j.caeai.2026.100677).

### 31. `savelkaclass2023` — Efficient Classification of Student Help Requests in Programming Courses Using Large Language Models

Jaromir Savelka, Paul Denny, Mark Liffiton, Brad Sheese (2023). *arXiv preprint*. DOI: [10.48550/arXiv.2310.20105](https://arxiv.org/abs/2310.20105).

**Dates:** submitted: 2023-10-31; version: v1. **Group:** Technical classifier.

**Design:** GPT-3.5/GPT-4 help-request classification against human-coded programming-course request categories.

**Bounded claim:** Fine-tuned GPT-3.5 approached human-rater consistency; classifying requested help is technically feasible.

**Limits:** Classification agreement is not evidence of policy fairness, learning, intent, or mastery; category label does not determine permission.

**Access:** arXiv primary abstract inspected; submitted 31 Oct 2023, v1.

**Primary verification:** [source 1](https://arxiv.org/abs/2310.20105); [metadata](https://arxiv.org/abs/2310.20105).

### 32. `savelka2023` — Thrilled by Your Progress! Large Language Models (GPT-4) No Longer Struggle to Pass Assessments in Higher Education Programming Courses

Jaromir Savelka, Arav Agarwal, Marshall An, Chris Bogart, Majd Sakr (2023). *Proceedings of the 2023 ACM Conference on International Computing Education Research V.1*. DOI: [10.1145/3568813.3600142](https://doi.org/10.1145/3568813.3600142).

**Dates:** published: 2023-08-07; published online: 2023-09-10; published print: 2023-08-07; created: 2023-09-10. **Group:** Model capability.

**Design:** GPT generations tested on 599 exercises across three postsecondary Python courses.

**Bounded claim:** GPT-4 could pass course assessments without human involvement, improving sharply on earlier GPT systems.

**Limits:** Benchmark does not measure student learning; model abilities and prompt/tool setup date rapidly.

**Access:** Author arXiv primary abstract inspected and ICER DOI verified.

**Primary verification:** [source 1](https://doi.org/10.1145/3568813.3600142), [source 2](https://arxiv.org/abs/2306.10073); [metadata](https://api.crossref.org/works/10.1145/3568813.3600142).

### 33. `sheese2024` — Patterns of Student Help-Seeking When Using a Large Language Model-Powered Programming Assistant

Brad Sheese, Mark Liffiton, Jaromir Savelka, Paul Denny (2024). *Proceedings of the 26th Australasian Computing Education Conference*. DOI: [10.1145/3636243.3636249](https://doi.org/10.1145/3636243.3636249).

**Dates:** published: 2024-01-29; published online: 2024-01-29; published print: 2024-01-29; created: 2024-01-02. **Group:** Help-seeking deployment.

**Design:** Constrained-assistant 12-week deployment; 52 students and over 2,500 queries in prior review.

**Bounded claim:** Assignment-specific help dominated; requests often lacked context; assistant-use/success associations are observational.

**Limits:** Selection/baseline skill confounding; repeated questions can reflect genuine difficulty; frequency alone does not identify gaming or mastery.

**Access:** ACM Crossref verified; parent inspects full text; ACE 2024 confirmed.

**Correction:** ACE 2024 (26th Australasian Computing Education Conference), 29 Jan 2024, pp 49–57 confirmed.

**Primary verification:** [source 1](https://doi.org/10.1145/3636243.3636249); [metadata](https://api.crossref.org/works/10.1145/3636243.3636249).

### 34. `shen2026` — How AI Impacts Skill Formation

Judy Hanwen Shen, Alex Tamkin (2026). *arXiv preprint*. DOI: [10.48550/arXiv.2601.20245](https://arxiv.org/abs/2601.20245).

**Dates:** submitted: 2026-01-28; revised: 2026-02-01; version: v2. **Group:** Adjacent skill RCT preprint.

**Design:** Randomized developer experiments learning new async Python library with or without AI.

**Bounded claim:** AI impaired subsequent conceptual understanding, reading, debugging on average; no significant mean efficiency gain; exploratory patterns suggest engaged uses can preserve learning.

**Limits:** Developer population, unfamiliar library, short task; interaction-pattern groups not randomized mechanisms; not undergraduate refusal policy.

**Access:** arXiv primary abstract inspected; v2 revised 1 Feb 2026.

**Primary verification:** [source 1](https://arxiv.org/abs/2601.20245); [metadata](https://arxiv.org/abs/2601.20245).

### 35. `shihab2025` — The Effects of GitHub Copilot on Computing Students' Programming Effectiveness, Efficiency, and Processes in Brownfield Coding Tasks

Md Istiak Hossain Shihab, Christopher Hundhausen, Ahsun Tariq, Summit Haque, Yunhan Qiao, Brian Wise Mulanda (2025). *Proceedings of the 2025 ACM Conference on International Computing Education Research V.1*. DOI: [10.1145/3702652.3744219](https://doi.org/10.1145/3702652.3744219).

**Dates:** published: 2025-08-02; published online: 2025-08-02; published print: 2025-08-03; created: 2025-07-31. **Group:** Programming performance.

**Design:** Within-subject controlled brownfield tasks with 10 undergraduate CS students, with/without Copilot.

**Bounded claim:** Copilot users were 35% faster and made 50% more solution progress; interviewees worried about explaining suggestions.

**Limits:** Tiny short-task sample; performance not delayed learning; repeated/order effects; mostly advanced students and evolving tool.

**Access:** Author arXiv primary abstract inspected; ACM ICER 2025 DOI verified.

**Primary verification:** [source 1](https://doi.org/10.1145/3702652.3744219), [source 2](https://arxiv.org/abs/2506.10051); [metadata](https://api.crossref.org/works/10.1145/3702652.3744219).

### 36. `sun2024` — Would ChatGPT-facilitated programming mode impact college students’ programming behaviors, performances, and perceptions? An empirical study

Dan Sun, Azzeddine Boudouaia, Chengcong Zhu, Yan Li (2024). *International Journal of Educational Technology in Higher Education*. DOI: [10.1186/s41239-024-00446-5](https://doi.org/10.1186/s41239-024-00446-5).

**Dates:** published: 2024-02-22; published online: 2024-02-22; created: 2024-02-21. **Group:** Programming quasi-experiment.

**Design:** Chinese educational-technology Python course; 82 students, 43 ChatGPT versus 39 self-directed; intact-class comparison.

**Bounded claim:** Behavior and acceptance shifted; assisted task achievement did not differ significantly between groups.

**Limits:** Methods report spring 2020 despite GPT-3.5 tool and inconsistent sex subtotals/instructor identity; reporting concerns; no causal upgrade to randomized individual trial.

**Access:** Springer publisher full text inspected; reporting inconsistencies flagged explicitly.

**Correction:** Publisher methods contain 2020 study-date inconsistency despite GPT-3.5 and inconsistent participant sex subtotals; flag rather than silently repair.

**Primary verification:** [source 1](https://doi.org/10.1186/s41239-024-00446-5), [source 2](https://link.springer.com/article/10.1186/s41239-024-00446-5); [metadata](https://api.crossref.org/works/10.1186/s41239-024-00446-5).

### 37. `xue2024` — Does ChatGPT Help With Introductory Programming?An Experiment of Students Using ChatGPT in CS1

Yuankai Xue, Hanlin Chen, Gina R. Bai, Robert Tairas, Yu Huang (2024). *Proceedings of the 46th International Conference on Software Engineering: Software Engineering Education and Training*. DOI: [10.1145/3639474.3640076](https://doi.org/10.1145/3639474.3640076).

**Dates:** published: 2024-04-14; published online: 2024-05-24; published print: 2024-04-14; created: 2024-05-24. **Group:** Direct CS1 experiment.

**Design:** Controlled CS1 experiment; 56 recruited, 48 usable screen recordings; Java/UML tasks plus closed-book evaluation.

**Bounded claim:** No significant short-term learning-performance advantage; AI users explored fewer conventional resources.

**Limits:** One short task; extra-credit recruitment; small sample; GPT-3.5-era; no proof of null effect in all settings.

**Access:** Author lab PDFs located and publisher metadata verified; indexed primary full-text excerpts inspected.

**Primary verification:** [source 1](https://doi.org/10.1145/3639474.3640076), [source 2](https://yuhuang-lab.github.io/paper/ICSE-SEET2024.pdf), [source 3](https://maiziezhoulab.github.io/paper/ICSE-SEET2024.pdf); [metadata](https://api.crossref.org/works/10.1145/3639474.3640076).

### 38. `yang2024` — Enhancing python learning with PyTutor: Efficacy of a ChatGPT-Based intelligent tutoring system in programming education

Albert C.M. Yang, Ji-Yang Lin, Cheng-Yan Lin, Hiroaki Ogata (2024). *Computers and Education: Artificial Intelligence*. DOI: [10.1016/j.caeai.2024.100309](https://doi.org/10.1016/j.caeai.2024.100309).

**Dates:** published: 2024-12; published print: 2024-12; created: 2024-09-25. **Group:** Structured-tutor comparison.

**Design:** 11-week PyTutor comparison; 35 users versus 36 comparison students; hint tiers including pseudocode, cloze and code.

**Bounded claim:** Publisher abstract reports improved engagement/completion/exercise success especially weak-baseline students, with potential overreliance warning.

**Limits:** ABSTRACT ONLY; design/randomization and independent-retention details not verified; authors' broad learning conclusion exceeds audited outcomes.

**Access:** ABSTRACT ONLY: publisher abstract; full text blocked. 2024 vol 7 article 100309.

**Primary verification:** [source 1](https://doi.org/10.1016/j.caeai.2024.100309), [source 2](https://www.sciencedirect.com/science/article/pii/S2666920X24001127); [metadata](https://api.crossref.org/works/10.1016/j.caeai.2024.100309).

### 39. `yilmaz2023` — The effect of generative artificial intelligence (AI)-based tool use on students' computational thinking skills, programming self-efficacy and motivation

Ramazan Yilmaz, Fatma Gizem Karaoglan Yilmaz (2023). *Computers and Education: Artificial Intelligence*. DOI: [10.1016/j.caeai.2023.100147](https://doi.org/10.1016/j.caeai.2023.100147).

**Dates:** published: 2023; published print: 2023; created: 2023-06-08. **Group:** Direct course experiment.

**Design:** Small undergraduate pre/post programming-course study; N=45 in prior review; ChatGPT practice 21 versus control 24.

**Bounded claim:** Prior review reports higher computational-thinking scale, self-efficacy, motivation scores with AI access.

**Limits:** Scale changes not equivalent to independent coding/retention; small single-course sample; randomization details require full-text recheck before causal label.

**Access:** DOI/title/authors verified; publisher record found but full text blocked; outcome details inherited from prior review.

**Primary verification:** [source 1](https://doi.org/10.1016/j.caeai.2023.100147), [source 2](https://www.sciencedirect.com/science/article/pii/S2666920X23000267); [metadata](https://api.crossref.org/works/10.1016/j.caeai.2023.100147).
