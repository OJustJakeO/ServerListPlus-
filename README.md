# ServerListPlus – Paper Edition

Maintained by **FishCrazy004**. Original ServerListPlus project and upstream code copyright remain attributed to Minecrell and other original contributors.

A maintained Paper-only continuation of ServerListPlus.

## Current release

The current maintained Paper Edition release is **4.0.1**.

[Download ServerListPlus 4.0.1](https://github.com/OJustJakeO/ServerListPlus-/releases/download/v4.0.1/ServerListPlus-4.0.1.jar) · [Release notes](https://github.com/OJustJakeO/ServerListPlus-/releases/tag/v4.0.1)

## Compatibility

- Paper 26.4.1 and newer
- Java 25+
- Paper only; legacy proxy and alternative server adapters are not built

## Installation

1. Download the `.jar` asset from the GitHub Releases page.
2. Stop your Paper server.
3. Put `ServerListPlus-4.0.1.jar` in `plugins/`.
4. Start the server.

The plugin keeps the original identity and data directory:
`plugins/ServerListPlus/`.

If configuration files are missing, the plugin creates its defaults. Existing files are not intentionally deleted by the Paper Edition.

## Administrator branding

When an operator or a player with `serverlistplus.admin` joins, the plugin displays a short attribution and support message in chat. Regular players do not see this message.

## Features

The original shared core is retained, including its configuration, profile, placeholder, favicon, and scripting-related functionality. The Paper adapter has been updated to use Paper's native server-list ping event and Adventure components for MOTD output.

## Build and tests

GitHub Actions builds with Java 25 and runs the core tests. The workflow also boots a Paper 26.4.1 server, installs the generated plugin JAR, and sends a Minecraft server-list status ping to exercise the ping event.

The build produces a single plugin JAR in `Bukkit/build/libs/`. Releases attach the JAR and a SHA-256 checksum file. Verify the checksum before installing; server owners do not need source ZIPs.

## Project integrity

This project is open source under GPL-3.0-or-later. Copyright and attribution notices are retained. The repository includes the complete build patches and workflow so maintainers can inspect and reproduce the published plugin. The project does not use obfuscation or anti-analysis measures that would prevent legitimate auditing or maintenance.

## License

GPL-3.0-or-later. Original project copyright remains attributed to Minecrell.
