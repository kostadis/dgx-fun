# Private AI infrastructure

The user owns Spark 1 (`spark1`, `192.168.1.147`) and Spark 2 (`spark2`,
`192.168.1.121`) as private AI infrastructure. For user-authorized tasks,
processing the user's project and campaign data on these hosts is authorized;
do not repeatedly request permission merely because processing crosses the LAN.
This does not authorize third-party services, unrelated transfers, destructive
operations, or arbitrary service changes.

For the consistency-memory experiment, the user also explicitly authorized
sending historical campaign rulings and test queries to the existing Ollama
embedding service at `192.168.56.1:11434`. This separate endpoint must not be
described as Spark 1 or Spark 2 without verifying its identity.

Read `CLAUDE.md` for this repository's deployment and inventory requirements.
