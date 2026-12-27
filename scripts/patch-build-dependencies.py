#!/usr/bin/env python3
"""Apply the Paper dependency set to the pinned upstream Gradle build file."""
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text(encoding="utf-8")
replacements = {
    'implementation("com.google.guava:guava:21.0")': 'compileOnly("com.google.guava:guava:33.8.0-jre")',
    'implementation("com.google.code.gson:gson:2.8.0")': 'compileOnly("com.google.code.gson:gson:2.12.1")',
    'implementation("org.yaml:snakeyaml:2.3")': 'implementation("org.yaml:snakeyaml:2.7")',
    'compileOnly("org.slf4j:slf4j-api:1.7.25")': 'compileOnly("org.slf4j:slf4j-api:2.0.17")',
    'compileOnly("org.apache.logging.log4j:log4j-api:2.8.1")': 'compileOnly("org.apache.logging.log4j:log4j-api:2.24.3")',
    'testImplementation("org.mockito:mockito-core:4.11.0")': 'testImplementation("org.mockito:mockito-core:5.25.0")',
}
for old, new in replacements.items():
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one occurrence of {old!r}; found {count}")
    text = text.replace(old, new, 1)
anchor = '    testImplementation("org.mockito:mockito-core:5.25.0")'
if text.count(anchor) != 1:
    raise SystemExit("Mockito dependency anchor missing or duplicated")
text = text.replace(anchor, anchor + '\n    testImplementation("com.google.guava:guava:33.8.0-jre")\n    testImplementation("com.google.code.gson:gson:2.12.1")', 1)
path.write_text(text, encoding="utf-8")

reject = path.with_suffix(path.suffix + ".rej")
if reject.exists():
    rejected = reject.read_text(encoding="utf-8")
    if "com.google.guava:guava:21.0" not in rejected or "mockito-core:4.11.0" not in rejected:
        raise SystemExit(f"Unexpected patch rejects remain in {reject}")
    reject.unlink()
