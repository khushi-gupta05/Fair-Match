# Setup and user guide

Use the existing root `.venv` and launch command in [README](../README.md). Required application packages are pinned in [app requirements](../app/requirements.txt); research dependencies in [requirements](../requirements.txt). Clean-machine installation is not certified.

The app loads `models/all-MiniLM-L6-v2` locally or a complete local Hugging Face cache. `FAIRMATCH_MODEL_PATH` can specify another complete local copy. Resource caching reuses the model; no silent TF-IDF substitution occurs on model errors. Only when files are absent, explicitly provision once while online:

```powershell
$env:PYTHONPATH='src'
& '.venv/Scripts/python.exe' -m fairmatch.model_loader --download
```

The existing model requires no new download. [Model manifest](local_model_manifest.json) records its hashes. CPU inference is sufficient. Current local maximum is 256 tokens with right truncation; no OCR/chunk aggregation is implemented.

## Recruiter/reviewer workflow

1. Enter a job description and upload distinct PDF, DOCX or UTF-8 TXT resumes.
2. Choose lexical, semantic, Hybrid v1 (original), or Hybrid v3 (corrected partial evidence). Submit **Review candidates**.
3. Review ranks, actual scores/components, lexical evidence and parsed-text preview. Missing evidence is not proof of absent competence. Compare up to three candidates.
4. Only use voluntarily supplied, legitimate group labels for exploratory audits. The app never infers group labels from resumes. Equal/proportional policies are experiments, not recommended hiring rules.
5. Review original versus adjusted ranks and download results if appropriate. JSON exports contain personal text; store them accordingly.

Limits: 30 resumes, 5MB each, 30 PDF pages, 100,000 extracted characters/resume and 20,000 job characters. Empty/scanned PDFs, unsupported formats and duplicate normalized text are rejected. Encrypted PDFs unsupported. A parser error requires inspecting/replacing the file, not inventing missing content. Two-candidate demos cannot support top-10 fairness views; the app warns instead.

## Candidate/reviewer interpretation

Use evidence previews to identify unsupported claims or parsing omissions; the prototype does not verify identity, degrees or skills. No automated acceptance/rejection action exists. Unsupported traits cannot be inferred from school category.

## Privacy and troubleshooting

Use local synthetic demo inputs. Uploaded text is session-held, not intentionally persisted by parsing; clearing results is not guaranteed secure memory erasure and does not necessarily clear uploads. No public authentication or resource-isolation deployment is provided. A missing model error requires local files, not changing the scorer. The app now offers v1 and v3 separately; lexical remains the default. V3 reports job-fixed assessability, coverage and evidence states; null components are unavailable, not zero competence. Use frozen research outputs, not fresh upload batches, for the final research comparison. Native browser upload/download, accessibility and concurrent-user testing are not fully verified.
