# Did three decision files survive a local restore?

**Three of three files matched.** On 12 December 2026 the two existing decision briefs and their renderer were copied to one local archive and restored into a new directory. This was a real file operation on project materials. The events described inside the PDFs are fictional.

The result supports retaining this copy for a file-level comparison. Keep the business recovery question open. Neither the applications nor their underlying data were restored. The exercise cannot establish a recovery time, a data-loss tolerance or sustained effectiveness.

## Observation R1 · Scope fixed before the run

| Selected source | Size in bytes | Result |
| --- | ---: | --- |
| [Handover decision](../../output/pdf/handover-decision.pdf) | 4,133 | Same length and SHA-256 |
| [Dispatch decision](../../output/pdf/dispatch-decision.pdf) | 4,299 | Same length and SHA-256 |
| [Brief renderer](../../tools/render_brief.py) | 11,692 | Same length and SHA-256 |

These files were selected to compare two issued documents and their rendering code. Rebuilding the documents also needs source data and the rendering environment. The later IH-01 addendum falls outside this frozen sample.

**Collection** · PowerShell 7.7.0 recorded a manifest before archiving, the archive digest and the extracted manifest under one run ID. All three restored files also matched their sources in a separate Windows binary comparison before the Python evaluator was written. Compare against the [recorded observation](observation.json). Original working directories and the ZIP remain private. A public reader can check the two manifests and the included originals, then perform a new run. This cannot independently authenticate the original operator, timestamps or archive.

**Decision rule** · A complete set with matching names, lengths and digests qualifies as a byte match. A demonstrated difference is a mismatch. Preserve any unconfirmed files as well. Missing evidence, invalid sequence, conflicting keys or a broken baseline prevent an all-clear. Determine whether a missing row represents a collection failure or a missing file before attributing a cause.

## Reproduction

From the repository root, run `python -B examples/restore/compare.py` with Python 3.10 or later. It reads the saved evidence without creating a new archive. The [tests](test_compare.py) include an altered digest with unchanged size and two manifests omitting the same file.

For a **new** local rehearsal, use PowerShell 7 in a disposable copy of the repository. The [collector](rehearse.ps1) reads only the three selected sources and creates a new folder under `private/restore/`.

```powershell
$record = ./examples/restore/rehearse.ps1
python -B examples/restore/compare.py $record
```

Compare the restored files to the originals using a separate binary comparison. Preserve the run and investigate discrepancies before relying on a copy. Do not replace the published observation with a new run.

**Assessment limit** · This run checks one copy of three files. A formal assessment of restoration integrity would need an approved lab scope, a procedure agreed in advance, a verified [control reference](../../docs/RESEARCH.md) and a second person to repeat the comparison.
