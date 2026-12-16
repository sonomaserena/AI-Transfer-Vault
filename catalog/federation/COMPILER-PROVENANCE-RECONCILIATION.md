# Compiler provenance reconciliation and Dot Cloud transfer qualification

Date: 2026-12-15 Pacific. The pinned Repository Compiler commit remains `80c9ac6bb2c29acea4520a40b78c0da47023b678`. GitHub's Git commit metadata gives the authoritative root tree `dea6007face0eb86c53bdca6ed3510ae1326c3eb`. This replaces the previous manifest value `70255d34141d9e05aec734c9a1b3d9f850edc708`. The reason for the previous discrepancy is unestablished; historical Phase 1/2 reports are not rewritten, and earlier executions are not newly certified by this correction.

## Qualification evidence

The owner supplied Momo's ext-tasks pilot archive. Local archive inspection found 31 library files (177,030 bytes), all 30 manifest-recorded SHA-256 output hashes valid. The reported native compiler run used the above engine and public ext-tasks commit `09781e83a0ff0367b7df591ceb21ad9562d0e229` (tree `10720810135de4b9efc2157aac77170b39c23f2d`), with 4/4 compiler unit tests passing. The compiler execution itself was not rerun in regular ChatGPT.

A live bulk connector transfer test staged five exact library files (4,729 bytes) plus a warning README using a single Git tree and commit on ACP Agent Engineering branch `chat/dot-cloud-transfer-qualification`, commit `c99edf32e86a62fd67fa3ee6542b56f15e46f5b0`. All five blob IDs matched the local archive, both before and after commit. The hidden `.repository-compiler.json` and nested category path survived. Agent Engineering main remained `9925f632ee144082699c78abb30a19e57f6cd65b`. The branch is intentionally incomplete and must not be merged or indexed. Direct local ZIP-to-connector bulk transport remains unqualified; 26 of 31 library files were not uploaded. No upstream source snapshot, private compiler source or full batch was imported. No new credentials or paid infrastructure.

[Isolated transfer test](https://github.com/sonomaserena/acp-agent-engineering/tree/c99edf32e86a62fd67fa3ee6542b56f15e46f5b0/qualification/dot-cloud/ext-tasks)

## Remaining gates

Verify complete file transport, source-scope rights and acquisition, compiler output and federation integration before publishing the pilot as a production holding. Keep Cookbook frozen, A Place of Inquiry inactive, and the old acquisition branch intact until private recovery and separate retirement authorization are established. No automation has been installed.
