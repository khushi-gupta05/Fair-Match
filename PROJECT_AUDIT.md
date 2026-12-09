## Phase 6 application — 6 December 2026

Streamlit research prototype implemented using the existing pipeline. See [Phase 6 report](docs/PHASE_6_REPORT.md) for features, parser/UI tests, required dependencies and limitations. Local semantic execution and complete browser upload workflow remain unverified. No previous experiments or scores changed; Phase 7 requires explicit approval.
## Phase 5 implementation — 6 December 2026

Experimental evidence-conditioned hybrid scoring and cached lexical/semantic/hybrid pipeline delivered. See [Phase 5 report](docs/PHASE_5_REPORT.md) for methodology, objective alignment, tests and limitations. Seven new targeted tests passed; original artifacts preserved. No final comparative experiments run. Phase 6 prototype readiness is conditional on disclosed extraction limits and explicit owner approval; Phase 6 not started. Earlier entries below are historical.
## Phase 4 technical completion

All feasible Phase 4 tasks completed; 102 tests passed and 4,628 saved-rank explanations checked. See [completion report](docs/PHASE_4_COMPLETION.md) for the 12-job semantic review, objective-wise gaps and conditional Phase 5 readiness. Independent human semantic validation remains pending; no hybrid scoring implemented. Phase 5 requires explicit approval. Earlier milestone entries are historical.
# Current status: Phase 4 milestone, 4 December 2026

ETE Word report task cancelled by owner. Phase 4 lexical evidence implementation and 960-pair evidence export are available. 95 regression tests passed; 11 explanation tests passed after the final sentence-boundary fix. See [Phase 4 report](docs/PHASE_4_REPORT.md) for completed work, limitations and remaining independent semantic/rank-change validation. Phase 4 is not yet complete; Phase 5 is not authorized. Older entries below are historical.
# Current status ? 4 December 2026

Phase 3 technical experiments completed with relevance ranking primary and both allocation methods exploratory. Seven figures and verified results: [Phase 3 report](docs/PHASE_3_REPORT.md). ETE Word update awaits the missing existing report. Group-label legitimacy remains unverified; full-population utility is not claimed. Phase 4 is not authorized. Earlier status entries below are historical and superseded.

# FairMatch — Phase 0 Project Audit and Completion Roadmap

**Latest status — 2 December 2026, Phase 3 milestone:** Phase 3 is now authorized
and partially implemented/validated. Fairness metrics, deterministic quota reranking,
frozen-input evaluation and seven figure exporters are prepared; 84 distinct tests
pass. New real-data policy comparisons await the audit-required explicit primary
fairness-objective decision. Category meanings and paper alignment remain Pending
verification, non-blocking. See [Phase 3 report](docs/PHASE_3_REPORT.md) and
[progress](PROJECT_PROGRESS.md). Phase 4 is not authorized.

**Historical status — 2 December 2026, before Phase 3 approval:** approved Phase 2 is complete. Saved TF-IDF and
Transformer scores were evaluated on the frozen 197-pair, 12-job pool at K=5/10
plus MRR. Fifty-five tests passed across the main and independent-reference suites;
six figures were exported as PNG/SVG/PDF. See [Phase 2 report](docs/PHASE_2_REPORT.md)
and [progress](PROJECT_PROGRESS.md). No Phase 3 work is authorized. Historical
statuses below are retained as dated records, not current blockers or instructions.

**Latest status — 1 December 2026 workflow correction:** Phase 1 technical work is
complete; Phase 2 technical readiness is READY, awaiting explicit execution approval.
All 38 tests pass. Existing implementation, dataset, project objectives and documented
requirements guide development. Unavailable-paper alignment is **Pending verification**
and non-blocking. Write the final paper from actual implementation/results; compare
IPR-I later. This supersedes all older document-availability gates preserved below.
See [current readiness](docs/PHASE_2_READINESS.md) and [progress](PROJECT_PROGRESS.md).

Audit date: 30 November 2026. Scope: the current project working tree and the two supplied read-only cell snapshots. **Phase 0 only. No implementation phase has been started.**

**Phase 1 status update, 30 November 2026:** the user has now explicitly approved Phase 1. The text above describes the historical Phase 0 snapshot. Follow [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) for development status. A Phase 1 parser inspection corrected the earlier column-count finding below: the full annotation template has ten named columns plus an unnamed eleventh column; its nonempty value must be preserved.

**1 December 2026 milestone:** structural validation and report generation now pass, with 21 targeted tests passing on Python 3.14.6. See the [versioned validation summary](results/audit/phase1_3d94b55c6b87fae5/validation_summary.json). Phase 1 remains incomplete pending provenance, rubric/adjudication and coverage decisions; no labels were converted and Phase 2 has not begun.

## 1. Project overview and evidence standard

**Approved Phase 1 continuation, 1 December 2026:** the owner has confirmed
Gemini-generated, researcher-reviewed judgments, an unchanged 0–3 rubric and
evaluation restricted to each job's judged pool. These supersede earlier pending
provenance/scale/coverage proposals in this historical audit. The approved pipeline
now validates and publishes 197 joined pairs with both saved scores; 37 tests pass.
See [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) and [PHASE_2_READINESS.md](docs/PHASE_2_READINESS.md).
All labels remain unchanged, with uncertainty logged separately. Formal Phase 2
readiness remains NOT READY because IPR-I/Complete/Draft documents have not been
supplied for required alignment. No Phase 2 experiment has run.

FairMatch aims to rank resumes for a job using semantic compatibility, compare traditional and transformer methods, examine educational-background disparities, explore fairness-aware reranking, and provide evidence-based explanations. Ranking quality, fairness, and explanation quality are separate evaluation targets. A higher cosine similarity is not a calibrated probability of suitability, and equal group counts are not a universal definition of fairness.

The available implementation is a notebook research prototype, with saved predictions, proxy-label experiments, explanations, and annotation artifacts. It is not yet an integrated or independently validated matching application. There is a useful experimental foundation, but the existing evidence does not establish that the transformer is superior, that reranking improves every fairness criterion, or that explanations faithfully explain transformer decisions.

Evidence labels used throughout:

- **Verified:** directly inspected code, actual file contents, or lightweight read-only calculations over saved data. Source inspection verifies what code says, not successful execution in the current environment.
- **Recorded output:** a result stored in the notebook or exported file. It is historical execution evidence, not a newly rerun model experiment.
- **Reported scope:** information in the user's project brief. The four named research documents were not available for corroboration.
- **Inference / recommendation:** interpretation or proposed future work, not an established experimental finding.
- **Not verified:** missing evidence, unavailable documentation, runtime behavior not exercised, or a decision awaiting the project owner.

### Audit method and boundaries

Inspected every non-Git-internal project file: 23 existing files, including all 105 notebook cells, saved textual outputs, every CSV, the completed XLSX worksheet, both PNG charts, requirements, and editor configuration. CSV checks included schemas, missing fields, keys, distributions, joins, score/rank consistency, and annotation coverage. The workbook was read without editing through its XML contents; it has one worksheet and no cell formulas. Existing proxy metrics were independently checked using saved scores and labels, without running Python notebook cells or generating embeddings. The two supplied attachments contain only the first cell's source and its output, not a second full notebook.

No package was installed, no environment was reconfigured, no model was downloaded/trained/run, no dataset or result was overwritten, and no application was created. The only intended project change is this audit. Clean-kernel execution, dependency installation, tokenization/truncation behavior, annotation authorship, and research-paper claims remain **Not verified**.

Notebook references below use **one-based physical cell positions**, not execution counts. `[NB]` links to [01_dataset_analysis.ipynb][NB]. Stable cell IDs are provided for the most consequential findings.

## 2. Existing folder structure and important files

```text
Fair Match/
├── .git/                              Git metadata
├── .gitignore                        Empty
├── .vscode/
│   └── settings.json
├── requirements.txt
├── data/
│   └── pairs_longtext.csv
├── notebooks/
│   ├── 01_dataset_analysis.ipynb
│   ├── fairmatch_annotation_template.csv
│   ├── fairmatch_explainability_report.csv
│   ├── fairmatch_fairness_comparison.png
│   ├── fairmatch_utility_comparison.png
│   ├── fairness_utility_fairness_metrics.csv
│   ├── proxy_ranking_evaluation.csv
│   └── three_model_proxy_evaluation.csv
└── results/
    ├── fairmatch_explainability_report.csv
    ├── fairmatch_human_annotation_sheet.csv
    ├── fairmatch_human_relevance_template.csv
    ├── fairmatch_pooled_annotation.csv
    ├── fairmatch_pooled_annotation_completed.xlsx
    ├── fairmatch_ranked_results.csv
    ├── fairmatch_ranking_tradeoff.csv
    ├── fairness_aware_comparison.csv
    ├── model_score_comparison.csv
    ├── ranking_tradeoff_results.csv
    └── transformer_fairness_results.csv
```

There is no `src/`, `app/`, `tests/`, README, standalone Python script, package configuration, CI workflow, environment directory, or research-document directory in the inspected working tree. No applicable project `AGENTS.md` was found in the project or its immediate parent. This inventory concerns the current working tree, not historical Git versions or files elsewhere on the computer.

| File | Verified purpose and current content |
| --- | --- |
| [pairs_longtext.csv][DATA] | Source dataset: 960 rows, eight fields; no relevance labels. |
| [01_dataset_analysis.ipynb][NB] | Entire implementation: 105 code cells, no markdown cells. Notebook metadata records Python 3.12.0 and a `venv (3.12.0)` kernel. |
| [requirements.txt](requirements.txt) | 136 pinned requirements, including pandas, NumPy, scikit-learn, sentence-transformers, transformers, torch, matplotlib, Jupyter, and openpyxl. Installation/compatibility not tested. No Streamlit dependency. |
| [.gitignore](.gitignore) | Empty; no exclusion policy for environments, caches, or future confidential data. |
| [settings.json](.vscode/settings.json) | Only sets `git.ignoreLimitWarning` to true; no reproducible interpreter/run configuration. |
| [model_score_comparison.csv][SCORES] | 960 keyed pairs with TF-IDF and transformer scores. Exactly matches corresponding score strings in the ranked export. |
| [fairmatch_ranked_results.csv][RANKED] | 960 rows, 16 columns: source fields, both scores, old skill coverage/proxy labels, both original ranks, fairness selection flag and final fairness rank. |
| [proxy_ranking_evaluation.csv][PROXY2] | 24 job-method rows: TF-IDF and transformer on keyword-derived proxy labels. |
| [three_model_proxy_evaluation.csv][PROXY3] | 36 job-method rows: adds an alternating-group fairness ranking. It is not the same ordering as the final fairness rank export. |
| [transformer_fairness_results.csv][FAIR1] | 12 rows of top-10 group shares, misleadingly named selection rates. |
| [fairness_aware_comparison.csv][FAIR2] | 12 rows comparing original and balanced top-10 representation differences. |
| [fairness_utility_fairness_metrics.csv][FAIR3] | 24 rows; more accurately names the metric `selection_share_difference`. |
| [ranking_tradeoff_results.csv][TRADE1] | 12 rows measuring top-10 set overlap before/after quotas. |
| [fairmatch_ranking_tradeoff.csv][TRADE2] | 12 rows giving retained/replaced candidate counts for the later exported ranking. Set-retention results agree with the earlier tradeoff file. |
| [results explanation report][EXPLAIN] and [notebooks copy][EXPLAINCOPY] | 960 explanations each, nine columns. The two files are byte-identical. |
| [fairmatch_fairness_comparison.png][FAIRPNG] | Visually checked; plots mean absolute top-10 representation difference, 0.2833 versus 0. |
| [fairmatch_utility_comparison.png][UTILITYPNG] | Visually checked; plots the saved proxy metrics. Title does not disclose that relevance is proxy-based; legend overlaps the transformer bars. |
| Five annotation artifacts | See the complete inventory in Section 5; their names do not imply that all labels are completed or independently human-produced. |

### Research documents

| Requested document | Finding |
| --- | --- |
| FairMatch Draft Research Paper | Not present; contents and claims **Not verified**. |
| FairMatch Complete Research Paper | Not present; contents and claims **Not verified**. |
| FairMatch Project Progress Report | Not present; contents and claims **Not verified**. |
| FairMatch IPR document | Not present; intended novelty and claims **Not verified**. |

No PDF, DOCX, or other research manuscript is present. The user's brief supplies provisional scope; it does not substitute for the research documents. Document–implementation reconciliation must remain open until these are supplied. No paper conclusions have been inferred or rewritten.

## 3. Implementation status and notebook data flow

| Area | Verified status | Evidence |
| --- | --- | --- |
| Dataset inspection | Implemented exploratory checks and summaries | [NB], cells 1–3, 45–46, 54–58 |
| TF-IDF baseline | Implemented and saved scores exist | [NB], cells 4–5; [SCORES] |
| Transformer matching | Pretrained MiniLM bi-encoder and cosine similarity implemented; saved scores exist | [NB], cells 6–9 and repeated 47–49 |
| Ranking | Per-job score ordering and explicit ranks implemented | [NB], cells 5, 9, 73; [RANKED] |
| Fairness analysis | Educational-group descriptive statistics and top-10 representation analysis | [NB], cells 10–24, 42–44, 65, 77 |
| Fairness-aware ranking | Several experimental quota/order variants implemented | [NB], cells 17–18, 42, 50, 64–65, 75 |
| Explanations | Word overlap, fixed skill dictionaries, coverage and textual explanations | [NB], cells 25–30, 59–60, 78–81; [EXPLAIN] |
| Experience and combined score | Single-pair demonstration only; not integrated into exported ranking | [NB], cells 31–33 |
| Ranking evaluation | Proxy evaluation implemented; later human-label scaffolding incomplete and partly incorrect | [NB], cells 61–66 and 89–105 |
| Human annotation integration | Original pool and completed workbook exist, but workbook is never loaded by the notebook | [NB], cell 105; [POOL], [COMPLETED] |
| Application, ingestion, packaging | Not implemented in this working tree | Folder inventory |
| Automated tests/reproducible pipeline | Absent; notebook contains limited assertions/print checks | [NB], cells 80, 82, 92 |

Execution/data-flow map:

1. [NB] cell 1 loads [DATA] using a path relative to the notebooks working directory.
2. Cell 4 fits TF-IDF on all resume and repeated job texts, then scores aligned pairs. Cells 6–8 encode and score them with MiniLM.
3. Cells 10–24 inspect school groups and explore equal-count selection. Cells 25–33 demonstrate explanations and a weighted score for one pair.
4. Cells 34–53 compare models and reranking candidate sets, saving score/fairness/overlap CSVs. Cells 47–49 unnecessarily repeat transformer loading/encoding.
5. Cells 59–61 create a 31-keyword skill-coverage target and proxy relevance. Cells 62–66 evaluate and plot proxy ranking results, including alternating groups.
6. Cell 69 creates a 100-pair annotation sample. Cell 73 creates explicit original ranks. Cell 75 creates the final fairness rank; cells 76–77 audit it.
7. Cells 78–79 use a different, 38-keyword dictionary for explanations. Cell 83 exports the ranked dataset and explanations.
8. Cells 89–99 prepare a 960-pair rating template and human-label evaluation scaffolding. Cell 99 only validates/prints next steps even if labels are complete; it does not calculate and save final evaluation results.
9. Cells 101–105 restart execution counts at 1–5, reload the template, create a score-hidden full sheet and then a shuffled top-10 union pool. The notebook ends there. There is no completed-workbook import or final annotation-based comparison.

Recorded outputs contain no saved error objects, but execution counts are not globally sequential: cell 66 ran after cells 67–68, and cell 101 starts a new execution sequence. Cell 74 records that fairness ranks did not yet exist, followed by their creation in cell 75. This is exploration history, not proof of a clean end-to-end run. Several global names/functions are reused or redefined.

## 4. Dataset and preprocessing analysis

### Verified dataset facts

Source: [DATA], independently checked against [RANKED].

- **960 rows, 960 unique candidate IDs, 12 unique job IDs, exactly 80 rows per job.** Each candidate ID occurs for one job only. This is not a 960-candidate-by-12-job Cartesian matching benchmark.
- Eight fields: `candidate_id`, `job_id`, `is_top_school`, `school_category`, `resume_text`, `job_text`, `resume_wc`, `job_wc`.
- No blank/whitespace-only values in any source field. No exact duplicate rows, duplicate candidate–job keys, or duplicate full resume texts.
- Exactly 12 unique job texts; each job ID maps to one text. Repeated job descriptions across its 80 pairs are expected pair-table redundancy.
- Resume lengths: 175–196 whitespace-separated words, mean 182.5594. Job lengths: 181–188 words, mean 185.8333 across rows. Stored word counts agree with fresh whitespace counts for every row.
- School categories: A=319, B=152, C=323, D=166. Every A record has `is_top_school=1`; all B/C/D records have 0. Total group sizes: 319 versus 641.
- All eight raw fields in every ranked-export row agree with the source data when joined by candidate and job IDs.

| Job | Role stated in job text | Top-school / other candidates | Annotation pool size | Unjudged final fairness top-10 pairs |
| --- | --- | ---: | ---: | ---: |
| job000 | backend | 36 / 44 | 15 | 0 |
| job001 | mobile | 25 / 55 | 18 | 2 |
| job002 | data | 24 / 56 | 18 | 1 |
| job003 | backend | 20 / 60 | 16 | 2 |
| job004 | ml | 18 / 62 | 15 | 3 |
| job005 | ml | 24 / 56 | 16 | 3 |
| job006 | mobile | 28 / 52 | 19 | 1 |
| job007 | mobile | 33 / 47 | 15 | 0 |
| job008 | mobile | 27 / 53 | 16 | 1 |
| job009 | backend | 35 / 45 | 14 | 0 |
| job010 | frontend | 28 / 52 | 18 | 2 |
| job011 | mobile | 21 / 59 | 17 | 0 |

### Quality, provenance, and leakage concerns

**Verified textual pattern, inferred provenance:** resumes and jobs are highly templated. For example, the exact sentence “Introduced automation and reproducible environments that simplified onboarding and increased release confidence.” appears in 596 distinct resumes. Job descriptions contain repeated boilerplate, and educational phrases such as “renowned institution” and “public institution” appear in resume text. This suggests constructed/synthetic or heavily templated data, but the source, generation process, licensing, consent status, and intended category meanings are **Not verified**. There is no generator or data card.

The narrow length range and five role families limit generalization to long real resumes, mixed formats, unfamiliar jobs, and OCR/extraction errors. Exact uniqueness does not establish semantic independence. A future split should account for job/template overlap and the evaluation question rather than randomly splitting pair rows without analysis.

Preprocessing is minimal: TF-IDF performs its own default lowercasing/tokenization and English stop-word removal, while MiniLM receives raw text converted with `astype(str)` ([NB], cells 4 and 7). No explicit missing-text rejection, normalization policy, anonymization, section handling, document parsing, or maximum-length audit exists. `astype(str)` would turn missing values into text if missing data were later introduced, although the present dataset has no blank source values.

TF-IDF fits on the entire candidate/job corpus; each job is repeated 80 times in that fit. This is a transductive corpus configuration, not automatically label leakage, because the baseline uses no relevance labels. It must be disclosed and separated from any later held-out generalization claim. No train/validation/test protocol is implemented. Keyword-derived relevance also creates evaluation circularity in favor of lexical overlap; it is not independent evidence of semantic matching quality.

## 5. Dataset annotation and prediction joins

### Annotation artifact inventory

| Artifact | Rows and actual status | Origin / issue |
| --- | --- | --- |
| [fairmatch_annotation_template.csv][SAMPLE100] | 100 rows; all `human_relevance` fields blank | [NB] cell 69 samples with seed 42 and exposes proxy labels/coverage. Actual first header is whitespace, not `candidate_id`, although values are candidate IDs. It does not match the intended header in the generating code. |
| [fairmatch_human_relevance_template.csv][FULLTEMPLATE] | 960 rows; **9** ratings/reasons present, 951 blank | [NB] cell 89 originally writes a blank 0/1/2 template that exposes model scores/ranks. Nine ratings belong to job000. |
| [fairmatch_human_annotation_sheet.csv][FULLSHEET] | 960 rows; all labels and notes blank | [NB] cell 104 exports text/IDs without scores. |
| [fairmatch_pooled_annotation.csv][POOL] | **197 unique pairs**, all labels/notes blank | [NB] cell 105: union of TF-IDF and transformer top 10 per job; shuffle seed 42. This is the original pooled annotation file. |
| [fairmatch_pooled_annotation_completed.xlsx][COMPLETED] | **197 unique pairs, 197 ratings and 197 notes** | Completed counterpart, one sheet `fairmatch_pooled_annotation`, range A1:F198. No formulas. The notebook does not read it. |

The earlier full template and 100-pair sample are distinct workflows, not alternative names for the 197-pair pool. Preserve all versions until provenance is resolved. In particular, rerunning [NB] cell 89 would overwrite the full template and its nine existing labels with blanks; cells 69, 104 and 105 also write annotation files without overwrite protection.

### Verified completed-workbook joins

The composite key `(candidate_id, job_id)` joins all **197/197** workbook records one-to-one to [POOL], [DATA], [SCORES], and [RANKED]. There are:

- Zero duplicate completed-workbook keys.
- Zero missing or extra completed-workbook pairs relative to the original pool.
- Zero resume-text or job-text mismatches between the workbook and original pool.
- Zero unmatched completed-workbook predictions.
- Zero blank workbook labels or annotation notes.

The pool exactly equals the union of the saved TF-IDF and transformer top-10 candidate sets. Both methods therefore have 120/120 top-10 positions judged in the workbook. This establishes technical joinability, not label validity or independence.

Score exports are consistent up to formatting precision: the full annotation template's TF-IDF values differ from [RANKED] by at most approximately 5.0e-10; explanation transformer values differ by at most approximately 2.98e-8. These are rounding-level differences, not evidence of a different model run. Saved original/fairness ranks are complete, unique integers 1–80 per job. Use the keyed ranked export as the prediction source rather than row-order alignment.

### Label-scale mismatch and provenance

**Verified:** worksheet column E (`human_relevance`, rows 2–198) uses **1=Low, 2=Moderate, 3=High**, as supported by the note prefixes in column F. Distribution: **1:6, 2:62, 3:129**. The notebook's later metric functions and validator expect **0=Low, 1=Partial, 2=High** ([NB], cells 89, 91, 99).

Consequences:

1. The completed file uses `human_relevance`, while later evaluation defaults to `relevance_rating`.
2. The 0/1/2 validator would reject all 129 values of 3 if this file were connected directly.
3. If validation were bypassed, `rating > 0` would count even the six low-relevance pairs as relevant, and exponential nDCG gains would use a different scale.
4. Subtracting one is a plausible conversion only after confirming that the rubrics are equivalent; **no conversion has been applied**.

The notes are highly regular and frequently describe exact skill counts and exclusion of educational metadata. This does not establish whether a human, an AI assistant, a rule system, or a mixture produced them. Workbook creator/last-modified metadata is not proof of independent human annotation. **Annotator identity/process, AI assistance, reviewer validation, instructions, blinding and agreement are Not verified.** Until confirmed, call these “completed annotations of unverified provenance,” not independent human ground truth.

The nine full-template ratings use 0/1/2. If the workbook were provisionally shifted by minus one, six agree and three differ: **C000017–job000 (0 versus 2), C000014–job000 (1 versus 2), C000065–job000 (1 versus 2)**. This is a conditional comparison, not approval of that mapping. For C000017, the old note says Python and SQL are missing, while the actual resume explicitly mentions Python; SQL is absent. The workbook rates it highly based on other matches. These conflicts need adjudication, not automatic overwrite. Old notes also refer to missing experience even though no numeric years occur in these job descriptions.

### Missing judgments for fairness-aware selection

All 197 completed pairs have predictions, but **15 of the 120 final fairness-aware top-10 positions have no completed judgment**. These are outside the original two-model pool, rather than failed joins:

| Job | Candidate IDs and final fairness rank |
| --- | --- |
| job001 | C000146 (4), C000113 (5) |
| job002 | C000205 (5) |
| job003 | C000276 (4), C000261 (5) |
| job004 | C000393 (3), C000345 (4), C000379 (5) |
| job005 | C000464 (3), C000455 (4), C000465 (5) |
| job006 | C000498 (5) |
| job008 | C000653 (10) |
| job010 | C000842 (4), C000829 (5) |

Evidence: key-set comparison between [COMPLETED] and [RANKED], filtering `fairness_aware_rank <= 10`. Fourteen missing pairs belong to group 1 and one to group 0. Missing judgments are therefore not uniformly distributed across groups. Adding these 15 would make a 212-pair pool covering the current three methods' top 10, but would still not fully label all 960 pairs. This expansion is a recommendation requiring agreement, not work performed.

### What can eventually be evaluated

- **Precision@10:** after rubric/provenance validation, the original TF-IDF and transformer top 10s have full judgment coverage. Fairness-aware Precision@10 needs the 15 additional judgments. New models or different K may require more judgments.
- **Recall@10:** true recall over all 80 candidates per job requires knowing the total relevant population. The 197-pair pool does not provide this. Pool-relative recall must be explicitly named and must not be presented as full-corpus recall.
- **MRR:** requires reliable relevance labels up to the first relevant candidate, or full labels for jobs with no relevant candidate encountered. A cutoff version should be named MRR@K. Unjudged candidates must not silently become nonrelevant or disappear from ranking positions.
- **nDCG@10:** the ideal denominator must use the defined judgment universe, not only the method's own retrieved top 10. A pooled judgment denominator can support an explicitly limited pooled evaluation; it is not guaranteed to equal the full-corpus ideal.

Do not filter to judged rows and then take the first ten: that changes the evaluated retrieval task. Freeze the relevance threshold, gains, cutoff, tie policy, unjudged policy, and zero-relevant-job treatment before reporting comparisons.

## 6. Models and techniques already implemented

### TF-IDF

[NB] cell 4 uses `TfidfVectorizer(stop_words="english", max_features=5000)` on the combined resume/job text corpus, transforms both sides, and computes pairwise cosine similarity in a loop. No supervised training is present. It is a legitimate lexical baseline with saved outputs, but fitting on repeated job rows, default tokenization, vocabulary/IDF persistence and reproducibility need documentation. Default tokenization is not designed specifically for technical strings such as C++, hyphenated skills, or aliases.

### Transformer

[NB] cells 6–8 and 47–49 load `SentenceTransformer("all-MiniLM-L6-v2")`, encode 960 resumes and 960 repeated job texts, then apply scikit-learn cosine similarity to each aligned pair. Recorded embedding shapes are `(960, 384)` for both sides. Cosine similarity handles vector magnitude; lack of an explicit normalize option is not itself a cosine-scoring bug.

This is pretrained bi-encoder inference, with no evidence of project-specific fine-tuning, cross-encoder scoring, multiple transformer comparisons, or a learned ranking objective. The same 12 job texts are redundantly embedded 80 times each and the entire embedding stage is repeated later. Model revision, tokenizer configuration, device, sequence-length limit, truncation counts, runtime/library manifest, embeddings, and timing are not saved. Exact reproducibility in this machine's environment is **Not verified**.

The 175–196-word inputs can occupy more subword tokens than words. Whether important evidence was truncated is **Not verified**; inspect the actual selected tokenizer/model configuration in a future phase instead of assuming all content was encoded.

### Fairness reranking variants

Three materially different within-top-10 ordering rules occur in [NB]:

| Variant | Location | Behavior |
| --- | --- | --- |
| Equal quotas, score-sort selected set | Cells 17–18, 42, 50 | Select group quota candidates, then sort selected candidates by transformer score. Earlier quota versions lack a full deficit-fill policy when a group is too small. |
| Alternate groups | Cells 64–65 | Alternate sorted group 0 and group 1 candidates until ten are selected; append remaining candidates in score order. Used for saved proxy utility. |
| Group 1 first, then group 0 | Cell 75, ID `2de27fb0` | Select up to five per group, fill deficits, concatenate group 1 then group 0; assign ranks in that order, then append others by score. Used in [RANKED] and [EXPLAIN]. |

Current data have enough candidates in both groups, so the three approaches choose the same quota sets. However, order affects nDCG, reciprocal rank and exposure. The alternating version and final exported version have different full orders for **all 12 jobs**. In the final export, ranks 1–5 always belong to group 1 and 6–10 to group 0. Balanced top-10 membership therefore does not imply balanced position exposure. The saved fairness utility table must not be attributed to the final exported ranking.

### Explainability and experience

Early skill matching uses substring inclusion ([NB], cell 28), which can overmatch related tokens. Later versions use regular-expression word boundaries (cells 59, 78–79), improving exact-string support but still allowing `react` to match inside `react-native`. They do not handle negation, synonyms, evidence strength, required versus optional skills, or section context.

The explanation CSVs are internally consistent with the 38-keyword dictionary and formulas in cells 78–79: all 960 matched/missing strings and rounded coverage values agree with a read-only reconstruction. This verifies lexical occurrence support, not possession/proficiency or transformer attribution. The explanation describes keyword overlap alongside a semantic score; it does not identify which evidence caused that score or a fairness rank change.

Dictionary changes create incompatible fields with the same name:

- [RANKED] `skill_coverage` comes from the earlier 31-keyword dictionary and averages **0.199271**.
- [EXPLAIN] `skill_coverage` comes from the later 38-keyword dictionary and averages **0.360417**.
- **473 pairs differ by more than 0.0001** after accounting for output rounding. This is a definition change, not merely precision.
- The explanation dictionary detects **no job skills for job001 and job002**, so all 160 corresponding reports return zero coverage and “None detected” for missing skills, despite real requirements in the text. This must mean “not measurable with this dictionary,” not “no missing requirements.”
- For job000, the job explicitly requires Python, SQL, microservices, asyncio and Flask, but the final explanation dictionary captures only Python, SQL and Flask. Coverage therefore concerns detected keywords, not all stated requirements.

[NB] cell 31 extracts the maximum integer followed by `year(s)` or `yr(s)`. No source resume or job text contains a match to those patterns in this dataset. The saved demonstration returns 0 years on both sides, and cell 32 assigns a perfect experience score when the job extraction is 0. Unknown experience is being treated like no requirement. Decimal/range/date-based experience and overlapping employment would also need careful treatment.

Cell 33 demonstrates `0.60 * semantic + 0.30 * coverage + 0.10 * experience` for one pair, C000057–job000, with recorded score 0.705 / 70.47%. These weights are not validated, the result is not a probability, and this combined score is not part of the final dataset ranking. No global hybrid-model evaluation exists.

## 7. Existing experimental results and their limits

### Saved proxy-label ranking evaluation

Sources: [PROXY2], [PROXY3], [NB] cells 61–66. Proxy labels use coverage thresholds: below 0.30 → 0; 0.30 to below 0.60 → 1; at least 0.60 → 2. Counts: **566 zeros, 351 ones, 43 twos**. Labels 1 and 2 count as relevant.

The following are macro means across 12 jobs, rounded to four decimals. They are **proxy-label results, not human-ground-truth performance**. Recomputing the existing procedures from saved scores/proxy labels reproduced the 36 per-job rows to floating-point precision (maximum absolute difference approximately 1.11e-16).

| Method | Precision@10 | Recall@10 | Reported MRR (actually cutoff at 10) | nDCG@10 |
| --- | ---: | ---: | ---: | ---: |
| TF-IDF | 0.6333 | 0.1470 | 0.7083 | 0.6155 |
| Transformer | 0.5583 | 0.1300 | 0.6944 | 0.4531 |
| Fairness-aware, alternating groups | 0.5417 | 0.1251 | 0.6250 | 0.4352 |

The two-model and three-model files agree for their common methods. These results favor TF-IDF under this proxy definition, not the transformer. That does not establish TF-IDF superiority against independently judged semantic relevance.

The proxy dictionary detects only “communication” for job001, job002 and job011; none of their resumes receives a positive proxy label. All three jobs therefore contribute zero to the reported metrics, including nDCG with zero ideal gain. The skill list misses requirements such as iOS, SwiftUI, Hive, dbt, Trino and ELT. This is a major validity problem in the evaluation target, not evidence that all candidates for those jobs are irrelevant. Lexical proxies also favor methods that optimize lexical overlap.

### Other saved/verified descriptive results

| Finding | Value | Evidence and interpretation |
| --- | --- | --- |
| Mean TF-IDF score | 0.140896 | [SCORES]; raw score magnitude is not an accuracy measure. |
| Mean transformer score | 0.685946 | [SCORES]; not comparable as a calibrated probability to TF-IDF. |
| Spearman score correlation | 0.391931 | Recorded output, [NB] cell 35. Correlation is not relevance evaluation. |
| TF-IDF/transformer top-10 overlap | Mean 35.8333%; median 40% | [NB] cells 39–40, checked via the saved top-10 union. |
| Transformer group mean scores | Group 0: 0.685107; group 1: 0.687631 | Recorded output, [NB] cells 12–13. Small aggregate differences do not establish absence of bias. |
| Mean absolute top-10 share difference | 0.283333 before; 0 after quotas | [FAIR2], [FAIR3], [FAIRPNG]. Equal counts enforce the second value by construction. |
| Original/fair top-10 retention | Mean 85.8333%; median 85%; 17 replacements across 12 jobs | [TRADE1], [TRADE2]. Set retention is not relevance utility loss. |

### Fairness denominator correction illustrated without changing results

**Top-10 share** is selected group count divided by 10. **Group selection rate** is selected group count divided by that group's eligible population. [NB] cells 15–16 correctly compute the latter for job000, while cells 20–24, 42–44 and 77 often call the former a selection rate.

Read-only descriptive calculation from [DATA] and [RANKED]:

| Method | Selected group 1 / population | Selected group 0 / population | Group 1 minus group 0 selection-rate gap |
| --- | ---: | ---: | ---: |
| Transformer top 10 per job, pooled | 47/319 = 14.7335% | 73/641 = 11.3885% | +3.3451 percentage points |
| Exported quota top 10 per job, pooled | 60/319 = 18.8088% | 60/641 = 9.3604% | +9.4484 percentage points |

These aggregate checks are not a new fairness optimization experiment or a complete per-job analysis. They show why zero share difference cannot be called selection-rate parity. For job004 specifically, equal selection of five from 18 versus five from 62 yields rates **27.7778% versus 8.0645%**. The normative target—equal representation, proportional representation, equal selection opportunity, exposure, or another justified definition—requires discussion. Educational categories are an experimental grouping; their meaning and legitimacy as a fairness target must be documented, and no claims about gender/race/disability fairness follow from these data.

## 8. Bugs, risks, and technical debt

Priority: P0 = blocks defensible final results; P1 = necessary before integration/final experiments; P2 = maintainability/presentation improvement. No fixes were made.

| Priority | Finding and consequence | Precise evidence / proposed direction |
| --- | --- | --- |
| P0 | Completed annotations have incompatible schema/scale and unverified provenance | [COMPLETED] E2:F198 versus [NB] cells 89, 91, 99. Agree rubric, record provenance, preserve raw labels, adjudicate conflicts before conversion. |
| P0 | Fairness top-10 has 15 unjudged pairs; full-corpus recall and ideal gains are unknown | Section 5 key reconciliation. Expand judgments or explicitly restrict claims; never turn unknowns into zeros. |
| P0 | Human-label nDCG computes the wrong ideal universe | [NB] cell 91, ID `1a3b1d3c`: `ndcg_at_k` truncates relevance before sorting for IDCG. A better candidate outside top K cannot affect the denominator. Example: ordered labels `[1, 2]` with K=1 returns 1 in this function, whereas full-universe exponential-gain nDCG is 1/3. This is a mathematical source-code finding, not a new dataset metric. |
| P0 | Proxy target has severe dictionary coverage gaps and lexical circularity | [NB] cells 59–64; three zero-positive jobs. Treat historical proxy results as exploratory only. |
| P0 | “Fairness-aware” utility and exported fairness ranks use different orders | [NB] cells 64 versus 75; all 12 orders differ. Name/version variants and select a canonical method after discussion. |
| P0 | Selection-share metrics are mislabeled as selection rates | [NB] cells 20–24, 42–44, 77; [FAIR1], [FAIR2]. Use explicit denominators and state the target. |
| P0 | Running annotation-generation cells can erase entered labels | [NB] cell 89 overwrites [FULLTEMPLATE], which now contains nine labels. Preserve immutable originals and separate generation from annotation consumption in future work. |
| P1 | Human-evaluation pipeline is not connected or complete | [NB] cells 93–99 read the partial CSV, not [COMPLETED]; cell 94 skips any job with missing labels; cell 99 does not execute final evaluation. No exported annotation-based results exist. |
| P1 | Metric inconsistencies and weak tests | [NB] cells 62/64 compute reciprocal rank only inside top 10 but label it MRR; cell 91 uses full-list reciprocal rank. Later human pipeline omits Recall@K. Cell 92 only tests ranges and a length-10 example, so misses the nDCG denominator bug. Labels in output names remain `@10` even if function argument K changes. |
| P1 | Fair rank gives all first five positions to group 1 | [NB] cell 75; [RANKED]. Top-10 balance conceals position-exposure imbalance. |
| P1 | Two incompatible skill-coverage definitions share a name | [NB] cells 59–60 versus 78–79; [RANKED] versus [EXPLAIN]. Version extraction rules and distinguish proxy coverage from explanation coverage. |
| P1 | Explanation “missing skills” can falsely appear empty when extraction fails | [EXPLAIN], job001/job002; [NB] cell 79. Report unsupported/unknown extraction separately from no missing requirements. |
| P1 | Unknown experience is rewarded; weighted score is not validated/integrated | [NB] cells 31–33. Define missingness semantics, evidence extraction and whether a hybrid score is within scope. |
| P1 | Missing model/data provenance and evaluation protocol | [DATA], [NB] cells 4, 6–8, 47–49. Need data card, model revision, run metadata, split policy and frozen labels. |
| P1 | Mutable notebook globals make reruns ambiguous | `extract_skills` changes signature in cells 28/59; `skill_keywords` changes in cell 78; `ranking_comparison` changes meaning in cells 64/73; `fairness_results` changes type in cell 77. Reexecuting earlier cells after later ones can fail or silently alter definitions. |
| P1 | A latent wrong-order call exists | [NB] cell 64 computes `fair_metrics = evaluate_ranking(..., "transformer_score")`, which score-sorts and discards reranking, but then correctly replaces the reported values with explicit ordered calculations. Current saved results are correct for the alternating variant; the unused call is a maintenance trap. |
| P1 | Ties and edge cases are incompletely specified | [NB] uses both `sort_values` and `rank(method="first")`; implicit tie behavior depends on ordering. Earlier quota routines do not fill group deficits. One group, missing attributes, fewer than K rows, duplicate IDs and empty inputs need defined behavior. |
| P2 | Output paths and copies are inconsistent | [NB] writes some outputs in the current notebook folder, others in `../results`; duplicate explanation reports and overlapping tradeoff files lack a run manifest. |
| P2 | Historical notebook outputs and annotation schema require care | Cell 98 records zero labels; current [FULLTEMPLATE] has nine. **Phase 1 correction:** the current full template has ten named columns plus an unnamed eleventh column, agreeing with cell 103's 11-column observation. The extra value `requirements` appears for C000033/job000 and must not be silently discarded. [SAMPLE100] has a whitespace first header despite code specifying candidate ID. Preserve history and reconcile rather than guessing the causes. |
| P2 | Environment/setup is not reproducible yet | [requirements.txt](requirements.txt) is a broad 136-package pin list without a setup guide or verified environment; [NB] cell 67 runs `%pip install matplotlib` after plotting appears physically earlier. Installation was not attempted. |
| P2 | No library, tests, app, data documentation, or user guide | Working-tree inventory. Add only in agreed phases. |

## 9. Research methodology assessment

### What the evidence currently supports

The project demonstrates that TF-IDF and a pretrained transformer can produce different per-job rankings; equal-count quotas change selected candidate sets; fixed keyword rules can generate auditable lexical explanations; and an annotation pool can be built and joined to predictions. Saved proxy experiments are reproducible from their saved inputs.

### What it does not yet support

- General claims of improved transformer ranking accuracy, real-world recruitment effectiveness, or superior fairness.
- Independent human evaluation: annotation provenance and adjudication remain open.
- A causal claim that school background changes model scores. Educational cues occur in the input, but controlled counterfactual comparisons are absent.
- Equal opportunity or relevance-conditioned fairness: validated labels and a defined target are missing.
- Faithful transformer attribution: keyword overlap is an auxiliary explanation, not a causal decomposition of a neural score.
- Robust generalization, statistical significance, or stable effects across domains: there are only 12 job queries, with six mobile jobs and heavily repeated language, no uncertainty estimates, and no independent test set.
- A validated final hybrid score, trained FairMatch model, production deployment, or completed end-to-end application.

### Recommended research decisions, not adopted changes

1. Establish the intended scope from the missing research documents before adding new techniques. Resolve whether a pretrained semantic model plus postprocessing is the intended contribution; do not imply fine-tuning if none is required/performed.
2. Document dataset provenance and limitations. If synthetic, preserve its generator/seed and distinguish controlled experiments from external validity. If real, document permitted use and privacy handling.
3. Define the annotation rubric and AI-assistance disclosure. Seek independent human review of a suitable subset, disagreements and low-confidence cases; use inter-annotator agreement only when genuinely independent multiple annotations exist.
4. Freeze a primary evaluation protocol before tuning. Decide between a fully labeled corpus, expanded pooling, or explicitly limited judged-pool evaluation. Separate development choices from final evaluation claims.
5. Retain TF-IDF and the existing MiniLM as minimum baselines. Consider a transparent keyword baseline, BM25, or one additional semantic model only if the agreed scope and resources justify them. More models do not resolve invalid ground truth.
6. Justify the fairness objective, group semantics, utility floor and exposure treatment. Keep equal allocation as an explicitly named experimental baseline. Consider proportional and utility-constrained variants only after approval.
7. Assess model/explanation sensitivity to school phrases and technical paraphrases with controlled cases, while avoiding causal claims that exceed the experiment design. Include relevance utility when assessing fairness tradeoffs.
8. Report per-job results and macro means; use uncertainty appropriate to 12 queries, such as paired job-level resampling with its limitations. Do not treat 960 correlated pair rows as 960 independent query evaluations.
9. Validate explanations separately: correct extracted evidence, unsupported/missed requirements, missingness semantics, understandable presentation and, if claimed, faithfulness. Distinguish “not mentioned” from “does not possess.”

No additional model, fairness definition, ground-truth conversion, or publication claim has been selected by this audit.

## 10. Missing application and usability components

There is no existing UI or application module. Notebook printouts and CSVs are the current interface. End-to-end pipeline functions, input validation, document/text ingestion, job management, model caching, structured explanation objects, error handling, exports and app tests remain pending.

Recommended minimum recruiter demonstration: choose/paste a job, load candidate texts, compare baseline and semantic rankings, optionally apply an explicitly described reranking policy, inspect evidence for a candidate, and export rankings with method/run metadata. Show educational-group diagnostics as an audit view with clear definitions.

Recommended candidate demonstration: compare a resume with a selected job and show supported matches, requirements not found in the text, extraction uncertainty, and how any displayed score was formed. Do not present cosine scores as hiring probabilities or infer skills from absent text.

Pasted text and the existing dataset can support an initial demo. PDF/DOCX parsing, authentication, databases, hosted deployment and sophisticated recruiter workflows should be separately scoped if the research documents require them. These are recommendations only; no app has been created.

## 11. Prioritized completion roadmap

Each phase is separately reviewable. **Stop at every phase boundary and wait for explicit approval.** Proposed paths below do not yet exist unless linked as existing files. Preserve original data, labels, notebook and historical results; write versioned derived outputs. Small = a focused change/check; medium = several connected tasks; large = substantial validation, experimentation, integration or annotation effort. Actual elapsed time depends on available annotators, hardware and the submission deadline.

The order follows the requested Phase 0–9 sequence. Testing begins within each phase, even though Phase 7 consolidates robustness and reproducibility. Annotation validity precedes model comparison; relevance evaluation precedes fairness tradeoffs; integration and UI follow validated research components.

### Phase 0 — Understanding and audit (current phase)

- **Objective:** establish what exists and which claims remain unsupported.
- **Tasks:** inspect all available artifacts; reconcile keys/results; document defects, uncertainties and decisions.
- **Files:** create this audit only; inspect [NB], [DATA], [results/](results/) and [notebooks/](notebooks/).
- **Expected output:** evidence-linked audit and phase roadmap.
- **Dependencies:** access to available project files. Missing research documents remain an explicit verification gap.
- **Completion criteria:** audit delivered, existing project files unchanged, unknowns identified; user reviews the audit before Phase 1. Research-document reconciliation must be completed once supplied.
- **Effort:** medium.

### Phase 1 — Dataset, annotation and prediction validation

- **Objective:** establish trustworthy inputs and a versioned evaluation dataset.
- **Tasks:** read the four research documents when supplied; agree scope/provenance; define keys and data schema; confirm annotation process and rubric; preserve all raw annotation versions; adjudicate the nine overlapping ratings; agree any scale conversion; validate one-to-one joins and score precision; resolve the 100-pair header; decide judgment coverage and annotate the 15 missing quota-selected pairs if approved; freeze prediction/annotation manifests without regenerating model scores unnecessarily.
- **Likely files:** proposed `docs/data_card.md`, `docs/annotation_protocol.md`, `src/fairmatch/data_validation.py`, `tests/test_data_validation.py`, `data/processed/validated_annotations.csv`, `results/audit/annotation_join_report.csv`, `results/manifests/`; read [DATA], [FULLTEMPLATE], [POOL], [COMPLETED], [RANKED]. Existing raw files remain preserved.
- **Expected output:** documented annotation provenance/scale, validated keyed labels and predictions, explicit judgment coverage and unresolved-label register.
- **Dependencies:** audit approval; research documents or an explicit decision about proceeding without them; annotation provenance answers and human-review availability.
- **Completion criteria:** no unexplained duplicate/unmatched keys; every label has a known rubric/source; conflicts are resolved or explicitly withheld; exact top-K judgment coverage is reported; no unjudged pair is silently labeled zero. The chosen protocol states whether recall/full-universe nDCG are identifiable.
- **Effort:** medium, potentially large if extensive human annotation is selected.

### Phase 2 — Ranking evaluation and model comparison

- **Objective:** compare ranking methods using valid metrics and the approved label universe.
- **Tasks:** implement one metric module; correct IDCG; distinguish MRR from MRR@K; include Recall@K only with a valid denominator or explicit pool-relative naming; implement tie/unknown/zero-relevant policies; test mathematical examples including a best label outside top K; evaluate existing TF-IDF and MiniLM predictions first; add a baseline only if approved; report per-job and macro results with uncertainty appropriate to the query count.
- **Likely files:** proposed `src/fairmatch/evaluation.py`, `tests/test_evaluation.py`, `notebooks/02_ranking_evaluation.ipynb`, `results/ranking/<run_id>/`; preserve [PROXY2] and [PROXY3] as historical proxy results.
- **Expected output:** corrected, reproducible ranking evaluation tables and clearly labeled figures.
- **Dependencies:** Phase 1 labels, prediction manifest and protocol.
- **Completion criteria:** known-answer metric tests pass; original candidate positions are preserved; coverage accompanies each result; all reported methods use the same labels/definition; no unsupported full-corpus claims.
- **Effort:** medium.

### Phase 3 — Fairness evaluation and reranking

- **Objective:** measure a justified fairness target and its relevance-utility cost consistently.
- **Tasks:** agree group meanings and fairness objective; separate top-K shares from group selection rates; add position exposure and category-level diagnostics as appropriate; document current three variants; select one canonical implementation; handle scarce/absent groups, small K and ties; compare the unchanged baseline with approved quota/proportional/utility-constrained variants; evaluate utility using Phase 2 metrics and report tradeoffs, not only set overlap.
- **Likely files:** proposed `src/fairmatch/fairness.py`, `src/fairmatch/reranking.py`, `tests/test_reranking.py`, `docs/fairness_protocol.md`, `notebooks/03_fairness_evaluation.ipynb`, `results/fairness/<run_id>/`.
- **Expected output:** named/versioned rerankers, correctly defined fairness metrics, exposure diagnostics and utility-versus-fairness tables/curves.
- **Dependencies:** Phases 1–2; explicit fairness-objective decision; judgments covering compared selections.
- **Completion criteria:** exported ranks and evaluated ranks are identical; no duplicated/dropped candidates; policy constraints/deficit behavior are tested; denominators and comparison populations are explicit; utility and limitations are reported with fairness.
- **Effort:** large.

### Phase 4 — Explainability improvements and validation

- **Objective:** make explanations useful, text-supported and honest about uncertainty.
- **Tasks:** agree whether lexical explanations or model-faithful explanations are required by the paper; consolidate/version skill vocabulary and aliases; handle required/optional terms, compound skills and negation; attach evidence spans; separate unknown extraction from zero coverage; assess experience on texts where years/date evidence exists; decide whether the hybrid score is part of the final model; explain reranking changes separately from semantic similarity; review representative correct/incorrect explanations independently.
- **Likely files:** proposed `src/fairmatch/explanations.py`, `src/fairmatch/experience.py`, `configs/skills.json`, `tests/test_explanations.py`, `docs/explanation_protocol.md`, `results/explanations/<run_id>/`.
- **Expected output:** structured explanations with evidence and limitations, plus an error analysis/validation report.
- **Dependencies:** Phases 1–2; canonical ranking semantics from Phase 3 for rank-change explanations.
- **Completion criteria:** one defined coverage metric per purpose; unsupported requirements and unknown experience are not treated as confirmed facts; explanations cite actual text; validation includes mobile/data jobs and missing-evidence cases; any faithfulness claim is tested appropriately.
- **Effort:** large.

### Phase 5 — Integrate the FairMatch pipeline

- **Objective:** make the validated components runnable without notebook state.
- **Tasks:** extract reusable loading/scoring/ranking/evaluation/explanation components; define input/output contracts and configs; cache unique job embeddings; pin model revision and log run metadata; use deterministic tie handling; create a single batch entry point; preserve original notebook/results and verify parity against an approved reference run.
- **Likely files:** proposed `src/fairmatch/pipeline.py`, `src/fairmatch/models.py`, `scripts/run_pipeline.py`, `configs/default.yaml`, `pyproject.toml`, `tests/test_pipeline.py`, versioned output/manifests; update [requirements.txt](requirements.txt) only after dependency validation is authorized.
- **Expected output:** reproducible batch pipeline returning predictions, ranks, explanations and audit metrics from declared inputs.
- **Dependencies:** Phases 1–4 and agreed contracts.
- **Completion criteria:** no hidden global-state dependency; keyed output schemas validate; results match component reference outputs within declared tolerance; run cannot overwrite raw annotations; errors are actionable.
- **Effort:** medium.

### Phase 6 — Streamlit application and workflows

- **Objective:** provide a clear demonstration of the validated pipeline.
- **Tasks:** agree minimum recruiter/candidate workflows; implement dataset/pasted-text input, job selection, ranking comparison, evidence detail, fairness diagnostics and exports; cache resources; disclose score meaning and extraction uncertainty; add document upload only if included in scope.
- **Likely files:** proposed `app/streamlit_app.py`, `app/components/`, `tests/test_app.py`, `docs/user_guide.md`; authorized dependency updates to [requirements.txt](requirements.txt).
- **Expected output:** locally runnable research demo connected to Phase 5 components.
- **Dependencies:** Phase 5; UI scope and supported input formats.
- **Completion criteria:** main workflows work on reference and invalid inputs; displayed ranks/metrics match batch outputs; users can trace explanation evidence; no unsupported hiring-probability/fairness claim appears.
- **Effort:** medium; large if document parsing or deployment is added.

### Phase 7 — Testing, robustness and reproducibility

- **Objective:** verify correctness beyond the happy path and make reruns practical.
- **Tasks:** consolidate earlier tests; test blank/malformed text, duplicate keys, scarce groups, ties, non-English inputs where supported, long texts, aliases and model-loading failures; verify tokenizer limits; add controlled school-phrase and paraphrase sensitivity checks where approved; exercise a clean environment and documented run; record hardware/runtime and CPU feasibility; separate optional dependencies and document setup.
- **Likely files:** proposed `tests/`, `docs/reproducibility.md`, `scripts/validate_run.py`, optional `.github/workflows/tests.yml`; update [requirements.txt](requirements.txt) and [.gitignore](.gitignore) with approval for this phase.
- **Expected output:** test/robustness report, verified setup instructions and reproducible run manifest.
- **Dependencies:** Phases 5–6; earlier phases must already include their own focused correctness tests.
- **Completion criteria:** critical unit/integration tests pass; a clean-environment run is verified; results/versions can be traced; known limitations and unsupported inputs are documented; raw data/labels remain intact.
- **Effort:** medium.

### Phase 8 — Final experiments and research-paper reconciliation

- **Objective:** generate final evidence and align every research claim with it.
- **Tasks:** freeze protocols and model/config versions; run only agreed experiments; report utility, fairness, explanation validation, uncertainty and limitations; distinguish proxy, AI-assisted and independently human-reviewed labels; perform approved ablations/baselines; reconcile draft/complete paper, progress report and IPR claims; update tables/figures and methodology without overstating novelty or generalization.
- **Likely files:** proposed `results/final/<run_id>/`, `docs/experiment_protocol.md`, `docs/claims_evidence_matrix.md`; actual research-document paths to be identified when supplied.
- **Expected output:** final versioned results, evidence-to-claim matrix, and reviewed manuscript updates.
- **Dependencies:** Phases 1–7; research documents supplied; no tuning on the final evaluation labels without disclosure.
- **Completion criteria:** every reported number traces to code/config/data/labels; final method equals evaluated method; contradictions are resolved with the user; conclusions reflect uncertainty, annotation provenance and dataset limitations.
- **Effort:** large.

### Phase 9 — Documentation and demonstration

- **Objective:** make the final project understandable, reproducible and ready to present.
- **Tasks:** finish architecture/setup/user documentation; prepare a representative demo and failure-case walkthrough; document limitations and future work; create a final checklist and versioned release/archive only if requested; rehearse research questions and explain tradeoffs plainly.
- **Likely files:** proposed `README.md`, `docs/architecture.md`, `docs/demo_script.md`, `docs/final_checklist.md`, presentation/report files only when requested.
- **Expected output:** usable project handover and demonstration materials.
- **Dependencies:** Phase 8 results and reviewed claims; stable application.
- **Completion criteria:** another reviewer can follow setup/run instructions, reproduce core outputs and understand each claimed contribution; demo covers both successful behavior and limitations.
- **Effort:** small to medium.

## 12. Decisions and questions for the project owner

These are discussion items; the audit has not made the decisions on your behalf.

1. **Research source of truth:** Where are the draft paper, complete paper, progress report and IPR document? Which version is authoritative if they disagree? Any other source code or results outside this working tree?
2. **Dataset provenance:** Where did the 960-pair dataset originate? Was it generated/synthetic or adapted from real resumes? What defines A/B/C/D and top-school status, and are a generator, license or original data description available?
3. **Annotation provenance and rubric:** Who produced the completed workbook, using what rubric and tools? Was AI assistance involved? Were ratings independently reviewed? Is 1/2/3 intentionally Low/Moderate/High, and how should conflicts with the nine older ratings be adjudicated?
4. **Evaluation coverage:** Is full annotation of all 960 pairs feasible, or should the project use an explicitly limited pooled evaluation? Can independent reviewers annotate at least the 15 missing fairness-selected pairs and validate existing judgments? A larger pool may be needed for new methods/K values.
5. **Fairness goal:** Is the intended objective equal top-10 representation, proportional selection, equal selection rates, position exposure, or another research-defined criterion? The current files do not resolve this normative choice.
6. **Explanation/model scope:** Does the paper promise keyword-supported explanations, neural attribution, the 60/30/10 hybrid score, fine-tuning, or additional transformer models? The implementation presently supports only a subset of those possibilities.
7. **Delivery constraints:** What is the submission/demo deadline, available hardware and annotator time? Is the minimum demo local Streamlit with text input, or are PDF/DOCX upload and deployment required?

At the end of Phase 0, the next step was audit review and explicit Phase 1 approval. **Approval has now been received; only Phase 1 is authorized.** See [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md). Do not begin Phase 2 without further explicit approval.

## Appendix A. Verification limits and historical evidence

Verified by read-only inspection: complete working-tree inventory, all notebook source cells, saved results, both charts, workbook values, pair/text joins, data distributions, rank ranges, annotation coverage, explanation lexical consistency, existing proxy-metric consistency and selected numerical summaries. No stored model score was recomputed from a model.

Not verified: clean-environment dependencies, clean-kernel notebook execution, downloaded model revision/tokenizer limit, actual truncation, model inference determinism, real-world relevance, dataset provenance/licensing, independent human authorship, annotation agreement, research-document claims, broader Git history, or files outside the supplied project and attachments.

The supplied source snapshot is 169 bytes and contains the first data-loading cell. Its 161-byte output snapshot reports 960 rows and the eight source fields. Both agree with [NB] cell 1 and the actual data; their extensions do not represent full notebook/JSON documents. Neither attachment was edited.

SHA-256 fingerprints of principal audited inputs (for future comparison, not model-version identifiers):

| File | SHA-256 |
| --- | --- |
| [DATA] | `92c81597bbd67db301f56f544313a782e59af60f3ef39026354113a7a7531ff2` |
| [NB] | `7c0476e158ec22bc209af6a8d08633eb764e279d7ec7dcdc2ab902076829b0f8` |
| [POOL] | `463496aa990c0f83d8d7b4a87ad4b047f0ccd3e3472cf56c922f03c29c0ddab6` |
| [COMPLETED] | `884133ada0de3cdae8f2a893d76c83b60fe248d845058f8414cc1118b7a2138d` |
| [RANKED] | `8e823257ce744572ecaf43188fbed5c7843882191147db4c547b74319f3d730b` |

[NB]: notebooks/01_dataset_analysis.ipynb
[DATA]: data/pairs_longtext.csv
[SCORES]: results/model_score_comparison.csv
[RANKED]: results/fairmatch_ranked_results.csv
[PROXY2]: notebooks/proxy_ranking_evaluation.csv
[PROXY3]: notebooks/three_model_proxy_evaluation.csv
[FAIR1]: results/transformer_fairness_results.csv
[FAIR2]: results/fairness_aware_comparison.csv
[FAIR3]: notebooks/fairness_utility_fairness_metrics.csv
[TRADE1]: results/ranking_tradeoff_results.csv
[TRADE2]: results/fairmatch_ranking_tradeoff.csv
[EXPLAIN]: results/fairmatch_explainability_report.csv
[EXPLAINCOPY]: notebooks/fairmatch_explainability_report.csv
[FAIRPNG]: notebooks/fairmatch_fairness_comparison.png
[UTILITYPNG]: notebooks/fairmatch_utility_comparison.png
[SAMPLE100]: notebooks/fairmatch_annotation_template.csv
[FULLTEMPLATE]: results/fairmatch_human_relevance_template.csv
[FULLSHEET]: results/fairmatch_human_annotation_sheet.csv
[POOL]: results/fairmatch_pooled_annotation.csv
[COMPLETED]: results/fairmatch_pooled_annotation_completed.xlsx
