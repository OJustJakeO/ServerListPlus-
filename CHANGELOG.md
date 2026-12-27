# Changelog

## 4.0.1 – Paper Edition

- Show project attribution and Discord support details to operators and `serverlistplus.admin` users when they join.
- Add maintainer branding to plugin metadata while retaining upstream author attribution.
- Update Guava, Gson, SnakeYAML, Gradle, and test dependencies.
- Restrict GitHub Actions permissions and pin release actions to immutable commit SHAs.
- Publish only after automated tests and the Paper runtime/status-ping smoke test pass.
- Include a SHA-256 checksum with the release artifact.
- Verify the packaged plugin descriptor, maintainer metadata, startup, and server-list ping in the Paper smoke test.
- Add security reporting guidance, dependency monitoring, code ownership, and release process documentation.

- Add administrator-only join branding and support contact information.
- Restrict release publishing permissions to the release job.
- Publish versioned release assets with SHA-256 checksums.
- Harden dependency maintenance with Dependabot.
- Update Gradle to 9.9.4 with its official distribution checksum.
- Update Guava to 33.8.0-jre and SnakeYAML to 2.7 following dependency security review.


## 4.0.0 – Paper Edition

- Establish a Paper-only maintenance line.
- Target Paper 26.4.1 and newer with Java 25.
- Keep the original ServerListPlus plugin identity and data folder.
- Retain the shared core and existing configuration/profile functionality.
- Use Paper's native server-list ping event and listed-player API.
- Use Adventure components for MOTD updates while preserving legacy formatting.
- Modernise Gradle and dependencies for Java 25.
- Add automated core tests and a Paper 26.4.1 server-list ping smoke test.
- Produce one downloadable Paper plugin JAR.
