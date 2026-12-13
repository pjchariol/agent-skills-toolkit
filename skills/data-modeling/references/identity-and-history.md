# Model identity, relationships, and history

## Use business meaning to choose identities

For important relationships, state what each side means and its minimum and
maximum cardinality. Distinguish an unknown value from an inapplicable or
not-yet-assigned value. Give an assignment its own identity when repeated
assignments, attributes, or lifecycle events need to be distinguished.

Identify which values may change and what remains stable. Check the effect
of merging or deleting a referenced record, including whether historical
facts must remain attributable or whether references must be removed.

## Define the meaning of time explicitly

Ask whether a date means when something took effect, when the system learned
about it, or both. For intervals, decide whether boundaries are inclusive,
whether open-ended records exist, and whether overlaps or gaps are allowed.
Use representative cases such as an exact boundary, a corrected record, or
a future assignment to expose differences between candidate models.

For each invariant, name what must enforce it and whether enforcement depends
on several records or an external authority. Show which unanswered business
rule would change an identifier, relationship, or constraint.
