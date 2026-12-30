# தொல்காப்பிய அறிவுக் களஞ்சியம் | Tolkāppiyam Knowledge Commons

A Tamil-first, source-aware digital research environment for the Tolkāppiyam: primary text, iyal-level JSON data, commentarial editions, lexical and grammatical analysis, and computational rule representations.

## Live site
- GitHub Pages: https://neyakkoot.github.io/tolkappiyam-knowledge-commons/
- Research reader: https://neyakkoot.github.io/tolkappiyam-knowledge-commons/research.html
- Repository data: https://github.com/neyakkoot/tolkappiyam-knowledge-commons/tree/main/data

## Current architecture
- `index.html` — project landing page and scholarly overview.
- `research.html` — dynamic research reader. It fetches the iyal JSON resources directly from `data/` on the main branch.
- `portal.html` — retained learning and reading portal.
- `data/` — computational JSON files and supporting research datasets.

## Research data layers
1. **Primary text** — adhikaram, iyal, sutra number, stable identifier, source text.
2. **Commentary layer** — commentator, edition, publication year, page/folio, text segments, source citation and rights status.
3. **Linguistic analysis** — lexical concepts, morphology, syntax, semantics, examples and cross-sutra links.
4. **Computational rule layer** — machine-readable rule type, parameters, implementation status and test cases.
5. **Editorial provenance** — source edition, transcription method, OCR status, reviewer, confidence and revision history.

Commentary records should be separate from the primary sutra text so that multiple commentators and editions can be attached without overwriting the base text. Recommended future commentary record fields:

```json
{
  "commentary_id": "commentator-edition-sutra-segment",
  "sutra_id": "பொருள்-மரபியல்-001",
  "commentator": "உரையாசிரியர் பெயர்",
  "work": "உரை நூல் பெயர்",
  "edition": "பதிப்பு விவரம்",
  "year": null,
  "page": null,
  "text": "உரைப்பகுதி",
  "source_reference": "நூல் / பக்கம் / URL",
  "rights_status": "to_be_confirmed",
  "verification_status": "needs_review"
}
```

## Editorial and scholarly policy
- Preserve the primary sutra text as a distinct textual witness.
- Never silently merge commentary, paraphrase, editorial notes or model-generated interpretations into the source text.
- Record edition, page/folio and provenance for each commentary segment.
- Mark OCR/AI-derived content as unverified until reviewed by a qualified editor.
- Keep rights and permission status visible before redistributing copyrighted editions.
- Treat computational rules as hypotheses until tested against examples and expert review.

## Deployment
The repository root is intended for GitHub Pages. The research reader uses the `main/data/` raw-content path; keep filenames and the manifest synchronized when adding or renaming data files.
