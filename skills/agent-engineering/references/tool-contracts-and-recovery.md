# Design tool contracts and recoverable execution

## Expose bounded operations

For each tool, define validated input and output, identity and permissions,
side effects, and what constitutes success, failure, or an unknown outcome.
Expose focused operations the service can enforce. If an application uses
MCP, verify the supported capabilities against the target client and server
documentation before choosing an integration.

Keep authorization in enforceable application or service controls. Bind an
approval to the specific intended action and its inputs. If material inputs
change, obtain fresh authorization. Keep untrusted data separate from the
authority to invoke a tool.

## Recover from partial failure

Persist the minimum state needed to resume safely, including the approved
operation, attempt, and observed external result. When a request times out
after submission, check the outcome before retrying. Use a stable operation
identifier or idempotency support where the service provides it.

Specify retry limits, when to stop for review, and how to report incomplete
work. Test with benign synthetic operations that exercise a denial, duplicate
request, and uncertain result. Verify the recorded and external state as
part of the outcome.
