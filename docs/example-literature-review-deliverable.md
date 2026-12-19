# Example — Literature Review Deliverable

> **SYNTHETIC EXAMPLE.** All papers, authors, identifiers and results are
> fictional. Use this template for screening. Verify each citation and check
> the full texts before relying on the findings.
>
> Languages: [English](example-literature-review-deliverable.md) | [繁中](example-literature-review-deliverable.zh-TW.md)

This is the consolidated end-to-end output of the research-hub literature
pipeline (`search` → `literature-triage-matrix` → `research-design-helper`)
— the single document those skills add up to.

> **Using this template.** Keep the headings and italic instructions.
> Replace the sample content with your own sources and assessments.

| Field | Value |
|---|---|
| Topic | Do LLMs reproduce human-style cognitive biases on classic cognitive-science paradigms? |
| Scope | Anchoring / framing / persona effects; model scale, prompt detail, and applied-domain risk |
| Corpus | 6 papers — abstracts only, not full-text (synthetic) |
| Compiled | 2026-01-15 (synthetic date) |
| Pipeline | research-hub: `search` → `literature-triage-matrix` → `research-design-helper` |
| Evidence grade | Screening-grade triage — **NOT a systematic review** |

---

## 1. TL;DR

> *3–6 bullets: the headline findings, the main disagreement, the sharpest
> gap. A reader who stops here should still know what to do next.*

- **The abstracts report bias on different tasks.** S1 reports anchoring
  on numeric estimates. S3 reports bias-consistent responses on 22–61% of
  multiple-choice items across 12 categories.
- **The prompts cannot yet be ranked [G5].** S1 reports a reduction of about
  10% with simple prompts. S5 reports that self-auditing removes most of
  the effect on a different task.
- **Check the full texts next [G1].** None of the six abstracts reports a
  standardized anchoring effect for free responses. Check S1 and S5 before
  commissioning a new study.

---

## 2. Literature inventory

> *One row per source. Minimum columns: ID, citation, year, evidence type
> (empirical / conceptual), relevance grade with a one-line reason.*

| ID | Citation | Year | Type | Relevance |
|---|---|---|---|---|
| S1 | Reyes & Okafor — *Anchoring Effects in Instruction-Tuned Language Models* | 2024 | Empirical | **High** — direct anchoring evidence + negative result on simple mitigation |
| S2 | Lindqvist et al. — *Cognitive Bias Risk in LLM Decision Support: A Position Paper* | 2024 | Conceptual / position | **Medium** — risk framing; not an empirical anchor |
| S3 | Banerjee et al. — *BiasGrid: A 40-Model Benchmark of Cognitive Bias Prevalence* | 2025 | Empirical + benchmark | **High** — broadest controlled evaluation in the corpus |
| S4 | Sato & Pellegrini — *Persona Conditioning and Bias Susceptibility in LLMs* | 2025 | Empirical | **Medium** — adds a persona-moderator angle |
| S5 | Achebe et al. — *Self-Audit Prompting Reduces Anchoring in Generative Models* | 2024 | Empirical + framework | **High** — tests self-audit as an alternative to simple prompts |
| S6 | Voss & Hartman — *Cognitive Bias as an Adversarial Surface in LLM Recommenders* | 2025 | Empirical (applied) | **Medium-High** — biases as a manipulation vector in a deployed setting |

---

## 3. Per-paper summary

> *For each source: research question · method · sample · key findings
> (quantified ONLY where the source quantifies) · author-acknowledged
> limitation · how to use it. Never invent numbers the abstract does not
> give — write "not specified in abstract" instead.*

### S1 — Reyes & Okafor 2024 — Anchoring Effects in Instruction-Tuned Language Models
- **Question / method:** Does anchoring appear in instruction-tuned LLMs, and
  do prompt-based fixes remove it? Numeric-estimation tasks with seeded
  anchors; four prompt-based mitigation strategies compared.
- **Sample:** 8 instruction-tuned models; 1,800 estimation prompts.
- **Findings:** Anchoring is robust; the four prompt-based mitigations reduce
  the effect by only ~10% on average.
- **Limitation:** The abstract describes numeric estimates only.
- **Use as:** Evidence of a modest reduction on S1’s tasks.

### S2 — Lindqvist et al. 2024 — Cognitive Bias Risk in LLM Decision Support: A Position Paper
- **Question / method:** What cognitive-bias risks face LLM decision-support
  deployments? Conceptual synthesis; no measurement.
- **Sample:** None.
- **Findings:** Identifies five bias families as deployment risks; proposes a
  mitigation research agenda.
- **Limitation:** No empirical evaluation — agenda-setting, not evidence.
- **Use as:** Introduction §"why this matters"; motivation only.

### S3 — Banerjee et al. 2025 — BiasGrid: A 40-Model Benchmark of Cognitive Bias Prevalence
- **Question / method:** How prevalent are cognitive biases across many LLMs,
  and how does model size affect them? Multiple-choice benchmark; 12 bias
  categories; controlled prompt variation.
- **Sample:** 40 models × 600 items = 24,000 evaluations.
- **Findings:** Bias-consistent responses in 22–61% of items across the 12
  categories; models >70B reduce bias in roughly one-third of cases;
  detailed prompts help most biases but worsen confirmation framing.
- **Limitation:** The abstract gives no free-response results.
- **Use as:** Methods §"evaluation framework"; Results §"prevalence numbers".

### S4 — Sato & Pellegrini 2025 — Persona Conditioning and Bias Susceptibility in LLMs
- **Question / method:** Do assigned personas change bias susceptibility?
  Persona-conditioned evaluation across model architectures.
- **Sample:** Not specified in abstract.
- **Findings:** Analytical personas lower bias susceptibility; "expert"
  personas raise overconfidence bias.
- **Limitation:** The abstract omits the persona instructions.
- **Use as:** Discussion §"moderators of bias"; counterpoint on variability.

### S5 — Achebe et al. 2024 — Self-Audit Prompting Reduces Anchoring in Generative Models
- **Question / method:** Can a structured self-audit prompt mitigate
  anchoring? Proposes a two-pass "self-audit" prompt; compares to baselines.
- **Sample:** Not specified in abstract.
- **Findings:** Self-audit prompting removes most of the anchoring effect on
  the tested task family — where simple Chain-of-Thought did not.
- **Limitation:** Tested on a single task family.
- **Use as:** Methods §"mitigation frameworks"; direct counterpoint to S1.

### S6 — Voss & Hartman 2025 — Cognitive Bias as an Adversarial Surface in LLM Recommenders
- **Question / method:** Can cognitive biases be exploited to manipulate LLM
  recommenders? Black-box manipulation of item descriptions using bias
  principles.
- **Sample:** One recommender setup; multiple model scales.
- **Findings:** "Social proof" framing reliably boosts an item's
  recommendation rank; the manipulation is hard to detect.
- **Limitation:** One recommender setup; no mitigation evaluated.
- **Use as:** §"applied risk / biases as an attack surface".

---

## 4. Cross-paper synthesis

> *What the corpus agrees on, where it disagrees (name the papers), and how
> to reconcile. Flag low-evidence sources explicitly. Do not smooth over a
> disagreement — surface it.*

- **Convergence.** S1 and S3 report bias on different tasks. Their abstracts
  leave the size of any free-response effect unresolved.
- **Central disagreement — does mitigation work?** S1 reports simple
  prompt-based fixes cut anchoring by only ~10%; S5 reports a structured
  self-audit prompt removes most of it. They use different tasks and metrics,
  so the disagreement cannot be resolved from abstracts — it is itself a gap
  ([G5]).
- **Applied risk** is an emerging theme — S6 reframes cognitive bias as an
  exploitable manipulation surface, not only a fairness concern.
- **Moderators** — S4 adds that an assigned persona shifts susceptibility,
  which complicates any single "prevalence" number.
- **Low-evidence flag:** S2 is a position paper with no measurement — use it
  for motivation, never as an evidence anchor.

---

## 5. Research gaps

> *Describe what the available evidence leaves unresolved and how to check it.
> These questions come from six abstracts. A detail missing from an abstract
> may appear in the full text or in other studies.*

| Gap | Question or limitation | Abstract evidence | Next check |
|---|---|---|---|
| **[G1]** | None of the six abstracts reports a standardized anchoring effect for free responses. | S1 describes numeric estimates and S3 describes multiple-choice answers. | Check full texts for effect sizes, then pilot free responses if needed. |
| **[G2]** | Does anchor plausibility change the effect? | The abstracts do not say whether S1 or S5 varied plausibility. | Check their protocols for graded anchors before designing a dose-response test. |
| **[G3]** | Can the reported effects be compared? | The S1, S3 and S5 abstracts identify no common task and metric. | Compare task definitions and scoring rules in the full texts. |
| **[G4]** | Does the S3 result extend to free responses? | The S3 abstract reports rates only for multiple-choice items. | Check for a free-response replication on matched items. |
| **[G5]** | Which prompt reduces anchoring more? | The S1 and S5 abstracts describe different tasks and metrics. | Compare both methods on the same tasks with a common metric. |
| **[G6]** | How did S4 define a persona? | The S4 abstract names personas but omits the exact instructions. | Check the full text and supplement for the prompts. |

---

## 6. Open questions

> *Unresolved questions the corpus cannot answer that affect how the gaps
> should be prioritized. Distinct from gaps: a gap is closable by a defined
> study; an open question may need a judgment call or more reading.*

- **Q1:** Do S1 and S3 share scenarios? Compare item lists before treating the results as independent replications.
- **Q2:** What effect would matter in free responses? Estimate variability from relevant data before choosing a sample size. S3 reports multiple-choice rates.

---

## 7. Recommended next step

> *The single highest-leverage study the gap analysis points to, stated
> concretely enough to start. One paragraph + a scope line.*

**Check S1 and S5 for a comparable free-response test [G1] [G5].**
Read the full texts, check supplements and search for replications. If these
checks leave the question open, pilot the two methods alongside a control
prompt on the same model and tasks. Include a no-anchor condition and report
a standardized effect size with uncertainty for each method.

*Scope.* One model snapshot and one task family. Record the sample-size
rationale from Q2 in the planned `.research/design_brief.md`.

---

## 8. References

> *Full, resolvable references — arXiv ID / DOI + URL at minimum, ordered by
> ID. In a real deliverable these identifiers are real and resolve; the
> placeholder IDs below mark this as a synthetic example.*

- **[S1]** Reyes, A., & Okafor, N. (2024). *Anchoring Effects in
  Instruction-Tuned Language Models.* arXiv:XXXX.XXXXX (synthetic).
- **[S2]** Lindqvist, M., Park, J., & Mensah, K. (2024). *Cognitive Bias
  Risk in LLM Decision Support: A Position Paper.* arXiv:XXXX.XXXXX (synthetic).
- **[S3]** Banerjee, R., Cho, S., & Whitfield, T. (2025). *BiasGrid: A
  40-Model Benchmark of Cognitive Bias Prevalence.* arXiv:XXXX.XXXXX (synthetic).
- **[S4]** Sato, Y., & Pellegrini, L. (2025). *Persona Conditioning and Bias
  Susceptibility in LLMs.* arXiv:XXXX.XXXXX (synthetic).
- **[S5]** Achebe, C., Romano, D., & Idris, F. (2024). *Self-Audit Prompting
  Reduces Anchoring in Generative Models.* arXiv:XXXX.XXXXX (synthetic).
- **[S6]** Voss, E., & Hartman, G. (2025). *Cognitive Bias as an Adversarial
  Surface in LLM Recommenders.* arXiv:XXXX.XXXXX (synthetic).

---

## 9. Provenance & limitations

> *State the evidence level and remaining checks. Link each supporting file.*

- **Screening only.** All six abstracts and their identifiers are fictional.
  Search coverage is unknown. A detail missing from an abstract may appear
  in the full text.
- **Workflow.** `search` identifies candidates. `literature-triage-matrix`
  compares sources (§2–§4). `research-design-helper` informs the proposed
  next steps (§5–§7).
- **Files.** `example-literature-review-deliverable.bib` contains the
  references. `example-literature-review-deliverable.gaps.yml` records
  gaps and open questions.
- **Claim links.** This example has no companion manuscript. All six gaps
  have `linked_claim: null`. Add an ID only after verifying the matching
  claim in that manuscript’s `.paper/claims.yml`.
- **Before a pilot.** Broaden the search, check full texts and plan the
  sample size using Q2.
