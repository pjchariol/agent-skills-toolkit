# Define a prompt's output contract

## Specify what the consumer needs

Identify the required fields, accepted values, and what should happen when a
field is unknown, unsupported, or inapplicable. Decide whether a partial
result or an explicit failure is useful. Express required behavior separately
from default preferences. Place trusted instructions outside interpolated input
and delimit untrusted content so its role stays clear.

Choose examples that cover a meaningful ambiguity, such as an optional value
or a request outside scope. Check that the examples follow the same contract
as the instructions.

## Verify before downstream use

When software consumes the response, distinguish parsing, schema validation,
and business validation. A valid structure can still contain unsupported
claims or inconsistent values. Verify consequential fields against the
input, evidence, or application rules. If the application retries invalid
output, define the retry limit and the outcome on repeated failure.

Compare the revised and baseline prompts on the same normal and boundary
cases. Include a case with required information missing and check the
behavior as well as the output format.
