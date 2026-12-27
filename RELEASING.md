# Release Process

1. Finish the code and patch review on the default branch.
2. Update `CHANGELOG.md` and verify the source patches apply cleanly to the pinned upstream source archive.
3. Create a stable semantic version tag in the form `vX.Y.Z` (no prerelease suffix).
4. GitHub Actions builds with the version from the tag, runs the automated tests, boots Paper, and performs a real server-list status ping.
5. The release job runs only after the build job succeeds. It publishes the single plugin JAR and a `SHA256SUMS.txt` file.
6. Verify the release page and checksum before announcing the update.

Never publish a release from a failed or incomplete workflow. Do not overwrite an existing version tag or release.

## Updater requirements

When the in-plugin updater is implemented, it must check only fully published stable GitHub releases, verify the downloaded JAR against the published SHA-256 checksum, stage the update for the next server start using Paper/Bukkit's update mechanism, and reuse the currently installed JAR filename so repeated updates do not accumulate duplicate plugin JARs. It must never modify the plugin data/configuration directory.
