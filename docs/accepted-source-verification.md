# Verify a reviewed local source

The default `scripts/check_upstream_contracts.py --source REPO=PATH ...` mode
continues to check source layout, manifest name/version and SKILL.md identity.
It does not establish that the source is the reviewed revision.

Add `--accepted-source` with the same five explicitly supplied clones to check
the immutable commit **and tree** recorded in
[upstream-contracts.json](../test-corpus/integration/upstream-contracts.json).
Detached exact revisions are supported. The checker does not clone, fetch,
checkout, install, call a model or change the clones. Git must support
`--no-lazy-fetch`; missing Git, missing objects or missing worktree metadata
remain `unavailable`, never accepted. A known identity/content mismatch is a
failure, even when the plugin version is unchanged.

The bounded relevant set is the plugin manifest, each catalog SKILL.md and
the repository's explicit `shared_references` list (at most 32). Relevant staged,
unstaged or missing files fail. Direct comparisons with reviewed blobs also
detect changed content hidden by Git index flags. Text CRLF/LF representation
is equivalent; other content changes are not. Index/object inspection avoids
Git status/diff refreshes and never invokes configured clean/process filters.
Executable modes are compared on POSIX; Windows file-mode semantics are not
certified. Unlisted files and the entire
working tree are not certified. This is a local source diagnostic, not a
sandbox or authentication of where a clone was downloaded. Concurrent mutations
can invalidate a report; pause writers and retain the reported identities.

## Stage 1 and Stage 2 coverage

The Hub list follows actual reads in the accepted skills: shared
`research-protocol.md` and `source-claim-audit.md`; the gap dossier,
dead-end-history and contribution-typing references; the design helper's
Socratic prompts and design-brief template; and `docs/direction-review-contract.md`.
These carry literature-search scope, closest/contrary/versioned evidence, gap
importance/answerability/material/resource limits and human selection into
design. Checking their source identity prevents an incomplete local copy from
earning stronger verification. It does not execute or semantically validate
those scientific checks. The catalog does not duplicate Hub implementation.

## Future native-reader source and handoff coverage

The fixture `test-corpus/integration/native-reader-future-contract.json` is an
authored synthetic consumer contract, **not current accepted-source verification**.
It does not advance the historical Hub commit/tree/date/version, marketplace
cache metadata or manifest-only observation. The catalog owns this acceptance
guidance; the upstream Hub owns its schema, renderer and skill content.

For a separately reviewed future native-reader source, retain all 12 SKILL files
and eight existing references, then cover these four additional exact paths:

- `skills/research-hub/references/native-discovery-export.md`
- `skills/research-hub/scripts/render_native_reader.py`
- `src/research_hub/schemas/research-discovery-observations-1.0.json`
- `skills/research-hub/references/research-discovery-observations-1.0.json`

That is 24 skill/dependency paths plus the plugin manifest: 25 checked files.
The existing checker can compare Markdown, Python and JSON bytes using an
explicit candidate reference list. Synthetic Git tests exercise missing files,
content changes hidden by index flags, and manifest drift without editing the
active accepted snapshot. Default layout success is weaker than source
acceptance. Matching cache metadata does not accept new skill content.
This bounded set is not the complete memory/summary dependency closure. It does
not cover the changed paper-memory claims schema, YAML schemas, revision-history
schema or Zotero summary-note ownership guidance; it cannot establish those
runtime contracts. Plugin source metadata is not a package release or proof of
an installed host. Verify actual candidate bytes and packaged mirrors separately.

A future actual renderer handoff must retain supplied raw hits, discovered,
screened, included, reading-depth counts and core count, including unknown totals
and the distinction between works and versions. Preserve overlapping roles,
reading/access limits and existing assessment decisions; do not infer inclusion
or invent summaries. In each supplied language entrypoint, expose the supplied
counts and discoverable links to the selected `assessment-status.sidecar.json`
and `README.md` when those are part of the delivery. Check required links as
well as whether links already present resolve; JSON existing elsewhere is not
discoverability. Preserve original work/version-bound statuses in the sidecar.

The small HTML/JSON fixtures test these consumer requirements with authored data;
they do not execute the Hub renderer, install a host, read a paper, authenticate
evidence, validate the upstream JSON schema or establish translation parity.
Actual candidate output inspection and exact reviewed-source acceptance remain
separate gates. No source-content acceptance is earned by these fixture passes.

## Keep historical and runtime claims separate

The bounded Hub source review dated 2026-10-28 records commit `4d83b8b`
(plugin source metadata 0.5.14), covering 12 skills, 12 shared references and
the manifest. Its provenance and the earlier 0.5.4 acceptance are preserved in
[Hub source history](../test-corpus/integration/hub-source-acceptance-history.json).
The shared `checked_on` remains the historical 2026-10-19 date; it is not a
new review date for the other repositories. Marketplace `source.ref` remains
`master`: the reviewed commit is not an installation pin. The 25-path check
does not cover the full memory/summary dependency closure, an installed host,
model execution or scientific end-to-end acceptance. Plugin metadata 0.5.14
is not a Python package release or an installed-host version.

Neither mode verifies live models, installed host loading, runtime capability,
scientific quality or continuing validity. The existing
[runtime capability guidance](system-assessment.md#version-and-dependency-matrix)
requires probing the actual Hub callable/schema before claiming optional
source-audit support. A plugin version or a matching source file does not prove
that an installed wheel has those capabilities. No runtime probe is performed
by this checker; missing capability remains unavailable.

## Manifest-only cache metadata observations

The marketplace follows upstream branches, while the accepted snapshot above
remains historical. `test-corpus/integration/manifest-observations.json` records
**only** newer observed plugin manifests for cache-version alignment. Run:

```bash
python scripts/check_manifest_observations.py
```

An unchanged accepted version needs no observation. Every changed marketplace
version requires exactly one record matching canonical repository, plugin name,
version and branch ref, plus full commit/tree/manifest-blob identities and the
observed UTF-8 manifest text. Missing, duplicate, malformed, stale or mismatched
records fail closed, even when no sibling source clones are present. Synthetic
records in tests are not upstream evidence.

The offline validator binds recorded manifest bytes to their Git blob hash.
Commit/tree IDs are recorded provenance: it does **not** independently prove
commit-to-tree-to-path linkage or remote origin. A maintainer must verify that
lineage from the canonical source before adding a real observation. The Zotero
0.4.0 observation comes from commit `1a0492cbfb66da600daef8f34675f528cd5eeb14`
(tree `5a4a8f6b3c368c936bf609083e72861c89bc95aa`, manifest blob
`eaabcb7b42c437f8cf052b4079d44001f2228a60`; docs-only README chip alignment PRs #14/#15;
GitHub Release `v0.4.0` published on 2026-12-18; historical accepted baseline remains `0.3.1`).
The earlier Hub 0.5.10 observation and accepted source reviews through 0.5.20 are preserved in
the Hub source history. The active Hub 0.5.72 record (`research-hub` `v1.17.0`,
PR #372 + workflow checkpoint/acceptance PRs #374/#375, PyPI `research-hub-pipeline==1.17.0`) is a manifest-only
observation at commit `970ecbebce289f0b024651111e89e6cef6d75c55`, with tree
`bb14ca313d680fb87ab5cd035be335fa86cdf4f5` and plugin manifest blob
`1cb995ec3ad25151a717eebdd965757cbe371159`, not a renewed accepted-source
review. The accepted Hub baseline remains 0.5.20, and the floating installation
ref remains `master`. No source-content or host-loading acceptance is renewed.

The current academic-writing-skills 2.11.0 cache observation follows `main`
at commit `a80b8e719c12db6b053352d142599d0e0b59720d`, tree
`2d9c1fd03815abdd6f1cf97854a79849227ac73e` and plugin manifest blob
`af5b588718492ddc036f853ed3bb87674780a907` (GitHub Release `v2.11.0`, PR #89;
incorporates `v2.10.0` commit `7b06129550ab2a28b6d02c8ce9cffe84a44ab265`, PR #88).
The accepted snapshot remains 1.3.24. This refresh covers only the manifest.

The previous academic-writing-skills 2.9.0 cache observation was bound to commit
`f37d4cabb72134a7292c15320421d1be213a5871`, tree
`403d3bedaa956bf1fd7b4a33dd88471f9d7afcbf` and plugin manifest blob
`0cca8acf01c415d1f96c6d544853cd0512a8e139` (GitHub Release `v2.9.0`, PR #87).

The previous academic-writing-skills 2.8.2 cache observation was bound to commit
`1878310b5fa51afabdcd1757154852a4f3e8b8cd`, tree
`95eeabc3d1e2e8aab57c22004f760ca6ab50e994` and plugin manifest blob
`8351f84be47023ef6b5fcbefc3f38934a27100e5` (including docs-only badge-polish PR #85;
earlier `2.8.2` observation: commit `655db5d364e5967301d81d533ff360127415672b`,
tree `842f52bfba9a161d9c5ff42c07cf38d753c70f3b`).

The previous academic-writing-skills 2.7.3 cache observation was bound to commit
`d55b2143568661b34258b4ba287450b8cdeab70b`, tree
`998f6f919b939b4e868467226cb4c283411bfe85` and plugin manifest blob
`3c3b1971a5dc4a0ef0a3acdb072c38315967ee0f`.

The previous academic-writing-skills 2.4.0 cache observation followed `main`
at commit `b2252a859affb15ffb4bf3a86b6e077a2ebb82ef`, tree
`d0ea5a46e4a14679891326ff23e50b8490a8b68f` and plugin manifest blob
`5126babf9a95fee6523b2f4e76458abcc2dcb929`.

The previous academic-writing-skills 2.3.0 cache observation was bound to commit
`4ef6aea5486633ff0883f6116700d4df5ff0865a`, tree
`0a56c16f7e84b1ab2dd3d96a2e011212c2b9cdc5` and plugin manifest blob
`b4f7429489d3c1443c67a764c36e35224df86d5f` (the accepted academic snapshot
remains 1.3.24). At that observed commit, the two
cataloged English entrypoints remain `skills/academic-writing-skills/SKILL.md`
and `skills/paper-review/SKILL.md`; upstream also contains four
`-zh-tw`/`-zh-cn` companion entrypoints. This cache-only update neither adds
those companions to the 17-skill catalog nor reviews their content, translation
parity or host loading. The floating installation ref remains `main`; it is not
a source pin.

The codex-delegate 0.1.7 cache observation is bound to commit
`70fe6b18a748bd183cc5f897f2c1f40fbdc1bcd3`, tree
`ab635dac1af4461b1a33bf139eee796ed09e9d1c` and plugin manifest blob
`fbbebe86f95ea742eff0a9ae235cda2b687efed4`; the accepted codex-delegate
baseline remains 0.1.5 and the floating installation ref remains `master`. The
antigravity-delegate 0.1.7 cache observation is bound to commit
`3c4753b6e83b05289f67a84be91a33f327525b69`, tree
`14c31d2d1e1cf95dab7b677131dcd70a6b9e4aeb` and plugin manifest blob
`6381e00bd9865076aef7e3ae5ebc673b91c5a407`; the accepted antigravity-delegate
baseline remains 0.1.3 and the floating installation ref remains `master`. No
source-content or host-loading acceptance is renewed for either delegate.

The validator still rejects extra records for an unchanged accepted version.

These observations never update accepted commits, trees, `checked_on`, human
verification dates, historical source tables or skill-content acceptance.
`--accepted-source` is intentionally unchanged: it first compares the accepted
manifest identity with the **current marketplace**, then checks source identity
and relevant content. After a cache version advances beyond the accepted
snapshot, this check fails even for the exact historical checkout. It is not a
way to certify the old baseline against changed current metadata. A matching
newer manifest can pass the default source-layout check but still cannot pass
`--accepted-source`; separate reviewed-source acceptance is required. Manifest
observations alone establish neither host installation, runtime behavior,
scientific quality nor release publication.
