# Diagnose local network and DNS problems

## Compare a working client with a failing client

Record the source network or interface, intended host name and address,
scheme and port, and the result from each client. Use the same intended
service and protocol in each comparison. Confirm which connection is
supposed to be allowed before treating a segment boundary as a fault.

Compare the resolver actually used and its answer on each client. Check
whether the difference comes from a local record, separate internal and
external answers, cached data, or a client override. Compare address families
when an IPv6 answer and an IPv4 answer could lead to different results.
Check whether the address is the one intended for that client's network.

## Follow the failing connection one layer at a time

If resolution yields the intended address, check the route and access policy
for that client, then whether the service is listening on the expected
interface and port. A failed ping alone gives limited evidence about the
application. A reachable port establishes only that a connection can be
opened there.

Verify the actual application path as well. If HTTPS or a reverse proxy is
involved, keep the intended host name when checking the certificate, proxy
routing, and application response. A response to a raw IP request can come
from a different virtual host or fail name validation. Keep DNS, connection,
TLS, and application findings tied to separate observations.

Use focused, read-only checks within the authorized lab. If a change to DNS
or network access is warranted, preserve the working management path,
document the old value, and verify the new behavior from both clients before
closing the working session.
