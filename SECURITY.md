# Security Policy

## Supported versions

Security fixes are provided for the latest stable ServerListPlus Paper release.

## Reporting a vulnerability

Please use GitHub's **Report a vulnerability** feature for this repository so that security reports can be sent privately. Do not publish exploit details, credentials, server addresses, or private player data in public issues.

If private vulnerability reporting is unavailable, open a minimal issue asking for a private contact route without including exploit details.

## Release integrity

- Stable releases are built by GitHub Actions after the build, tests, and Paper runtime smoke test pass.
- Release assets include a SHA-256 checksum file. Verify the JAR against that checksum before installing it.
- The plugin updater must only accept stable, published GitHub Releases and must verify the downloaded asset before staging it.
- Never place access tokens, signing keys, passwords, or other secrets in source files or workflow logs.
