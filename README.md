# ServerListPlus – Paper Edition

A maintained Paper-only continuation of ServerListPlus.

## Current release

The first maintained Paper Edition release is **4.0.0**.

## Compatibility

- Paper 26.4.1 and newer
- Java 25+
- Paper only; legacy proxy and alternative server adapters are not built

## Installation

1. Download the `.jar` asset from the GitHub Releases page.
2. Stop your Paper server.
3. Put `ServerListPlus-4.0.0.jar` in `plugins/`.
4. Start the server.

The plugin keeps the original identity and data directory:
`plugins/ServerListPlus/`.

If configuration files are missing, the plugin creates its defaults. Existing files are not intentionally deleted by the Paper Edition.

## Features

The original shared core is retained, including its configuration, profile, placeholder, favicon, and scripting-related functionality. The Paper adapter has been updated to use Paper's native server-list ping event and Adventure components for MOTD output.

## Build and tests

GitHub Actions builds with Java 25 and runs the core tests. The workflow also boots a Paper 26.4.1 server, installs the generated plugin JAR, and sends a Minecraft server-list status ping to exercise the ping event.

The build produces a single plugin JAR in `Bukkit/build/libs/`. Releases attach the JAR directly; server owners do not need source ZIPs.

## License

GPL-3.0-or-later. Original project copyright remains attributed to Minecrell.
