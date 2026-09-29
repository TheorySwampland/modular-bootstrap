# Kappa research continuation — 19 September 2026

This snapshot preserves the [updated shared conversation](https://chatgpt.com/share/6aae9cf8-7d4c-83ee-b3eb-a2ee8428a10f):
42 visible messages, comprising 19 numbered research rounds, a separate
no-Theta/half-open comparison, and the initial repository-access discussion.
The first 36 messages have the same IDs, order, roles and exact content as the
[17-round archive](../kappa-upper-bound-2026-09-18/README.md).
That earlier archive is unchanged.

The reported conditional record remains
\[
\kappa_{\rm explicit}=0.090169943749,\qquad
0<\kappa<\frac{5\sqrt5-11}{2}
=0.090169943749474241\ldots.
\]
The open endpoint is a lower bound on the attainable supremum, not a sharp
impossibility upper bound. Neither endpoint attainment nor a larger feasible
value is established in the new reports.

## New results and original downloads

| Research item | Reported result | Reading copy | Original note | Original ZIP |
|---|---|---|---|---|
| Round 18 | Full-spin and even Schur inverse log norms grow as \(\Theta(B)\), with asymptotic rate between \(4\pi\) and \(8\pi\) | [Report](rounds/round-18.md) | [Analysis](packages/kappa_round18/analysis.md) | [Package](archives/conjecture_D_kappa_round18.zip) |
| No-Theta/half-open comparison | The optimized construction retains the sufficient kappa range and has a unique first scalar at \(\Delta_1=a+b\) | [Report](rounds/no-theta-half-open-comparison.md) | [Comparison](packages/no_theta_half_open_kappa/comparison.md) | [Package](archives/no_theta_half_open_kappa_comparison.zip) |
| Round 19 | For subsequent short cells, a sufficient degree is \(\lceil6\sqrt{a(L+2)}\rceil\), for \(a,L\ge10^6\) | [Report](rounds/round-19.md) | [Analysis](packages/kappa_round19/analysis.md) | [Package](archives/conjecture_D_kappa_round19.zip) |

Read the [research summary](research-summary.md) for the assumptions, comparison
with the previous results, and remaining obstacle to increasing kappa.
The [complete conversation](conversation.md) includes all earlier reports,
with their attachments linked into the previous archive.

The comparison is an extension of the optimized delayed-gap construction;
it does not turn the paper's symbolic small-kappa statement into a numerical
theorem. Round 19 uses a different repair history and may give a different
limiting spectrum. This import does not adopt that variant or change the
manuscript or numerical implementation.

## Preservation and verification

All three new ZIPs and all 49 contained files are retained byte-for-byte.
Their source verification programs, certificates, replay logs and self-reviews
are included. The three embedded dependency ZIPs are also preserved, with
identical originals available in this or the previous snapshot.

- [Exact visible messages and citation metadata](source/conversation.json)
- [Compressed original public HTML](source/shared-page.html.gz)
- [Provenance and complete report index](source/provenance.json)
- [Attachment mapping](source/attachment-map.json)
- [Download hashes](source/download-checks.json)
- [Archival validation](source/archive-validation.json)
- [SHA-256 manifest](SHA256SUMS)

The extraction, rendering and archival verification are reproducible offline:

~~~sh
python3 -B source/extract_conversation.py --check
python3 -B source/render_transcript.py --check
python3 -B source/verify_archive.py
shasum -a 256 -c SHA256SUMS
~~~

Run these from this directory. They check source coverage, exact text and math
preservation, archive bytes, source manifests, dependencies and local reading
links. They do not execute the downloaded research programs.
The saved research certificates report arithmetic checks under the inherited
analytic premises; preserving them is not a new independent proof audit,
certificate replay, computed spectrum, or atom table.
