# Build evidence for retrieval-backed answers

## Prepare evidence that survives retrieval

Record source identity, section, version, and access metadata at ingestion.
Chunk around the units people need to reason about, such as a rule and its
exceptions, a table and its headings, or a code example and prerequisites.
Test whether chunks remain understandable outside their full document.

Enforce access constraints during retrieval. Use retrieval and ranking
methods that match the actual questions. Compare exact term matching and
semantic searches on representative queries when each could surface different
evidence. Limit the context to material needed for the answer and preserve
sources for any exact values that must survive summarization.

## Check retrieval and the answer separately

For a missed claim, check whether the source was indexed, retrieved, retained
in context, and used. Keep provenance through ranking and assembly. Check
whether the cited passage supports the specific claim and preserve conflicts
between current and old sources when the version determines the answer.

Include a case with inaccessible or insufficient evidence. Define what the
assistant should say, what question it can ask, or when it should stop rather
than treating an empty search as proof of absence.
