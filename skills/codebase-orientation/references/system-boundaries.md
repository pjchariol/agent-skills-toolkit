# System boundaries and data

## Map what crosses a boundary

- Use workspace manifests, dependency declarations, deployment files, and
  client or producer code to connect the repositories and services that matter
  to the requested flow. A repository may contain several deployable units, and
  one unit may depend on artifacts built from another repository.
- For a meaningful connection, identify the caller or producer, the receiver
  or consumer, the shared contract and its source, and how configuration or
  versions select the two sides. Explain whether the caller waits for a result
  or hands work off for later processing. Consult dependency locks or schema
  compatibility rules where they determine which versions can work together.
- For an inaccessible service, record the endpoint, topic, or interface visible
  from the accessible side and the expectations supported by client code or
  tests. Locate any available contract and identify the specific evidence that
  would answer the remaining question about the service.

## Follow the data that matters

- Follow one representative input through validation, business rules, state
  changes, storage, and delivery. Point to the mapping when a transport payload,
  domain object, and persisted record carry different fields or meanings.
- Identify who writes the data, where the authoritative state lives, and what
  the other components read or copy. When a queue, cache, or replica affects
  the flow, explain when the update becomes visible and what can still be stale.
  Consult transaction boundaries, retry handling, or expiry only when they
  change the behavior being explained.
- Use a sequence or data-flow diagram when the order or ownership is hard to
  convey in prose. Mark inaccessible components and inferred connections in
  the diagram and cite the files that support the visible interactions.

## Explain architectural choices from evidence

Describe what the components actually do before naming an architectural style
or pattern. Look for a decision record, issue, or relevant Git change when the
reason for a boundary matters to the user's next step. Code can establish the
mechanism. A confirmed motivation requires a source that explains the choice.
