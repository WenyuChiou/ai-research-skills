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
0.4.0 observation comes from commit `9313766a53f1335929e59520fd5c33adbae601b5`;
that is an unpublished source candidate, not a published release (latest checked
release v0.2.0). The earlier Hub 0.5.10 observation and accepted source reviews through 0.5.20
are preserved in the Hub source history. The active Hub 0.5.52 record
(`research-hub` `v1.11.0`, PyPI `research-hub-pipeline==1.11.0` wheel SHA-256
`8429d4e320cd0d101a2e352cf5e34f175cec2949d8330f3229641e2cc6696993`) is a
manifest-only observation at commit `385672c2a021055e638db6c8651bab7e8a1251a7`,
with tree `cf185158307a4226fb93d5b505def7679f2eaac4` and plugin manifest
blob `07a12030e2dd3e70186cf4f8ace95ae02c13f43c`, not an accepted-source
review. The accepted Hub baseline remains 0.5.20, and the floating installation
ref remains `master`. No source-content or host-loading acceptance is renewed.
The academic-writing-skills 2.1.0 cache observation is bound to commit
`dda89236d43e40dbc47fb255a94cccee0b033e72`, tree
`1585189832b12123473f9b8d867e5e5b25d99455` and plugin manifest blob
`66ca09f4bd7f46d763f517bd31bbc5e2d28dbe69` (adapter provenance:
`adapter_version` `1.0.0`, `verified_files` `180`, `manifest_sha256`
`2315e0abb55014d081984a8498f2bd74b8a7e27cfebddef959269c1d563d4918`). The
accepted academic snapshot remains 1.3.24. At that observed commit, the two
cataloged English entrypoints remain `skills/academic-writing-skills/SKILL.md`
and `skills/paper-review/SKILL.md`; upstream also contains four
`-zh-tw`/`-zh-cn` companion entrypoints. This cache-only update neither adds
those companions to the 17-skill catalog nor reviews their content, translation
parity or host loading. The floating installation ref remains `main`; it is not
a source pin.

The codex-delegate 0.1.7 cache observation is bound to commit
`5b3d10112237e64716a685ec07170cb951e26c2d`, tree
`a93cb546d601a3054cd0179d644895e0976c2b17` and plugin manifest blob
`fbbebe86f95ea742eff0a9ae235cda2b687efed4`; the accepted codex-delegate
baseline remains 0.1.5 and the floating installation ref remains `master`. The
antigravity-delegate 0.1.5 cache observation is bound to commit
`8f48484a41768fed3b67cbe37b41f57757dd7349`, tree
`cfb9a366c3c75776557047b5a3d222ccdb27f5e4` and plugin manifest blob
`92c119c72852a3317dbbddce81fb4776404bede4`; the accepted antigravity-delegate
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
