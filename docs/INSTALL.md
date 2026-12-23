# Installing AREP

AREP is an Agent Skill, not a standalone runtime. Installing it places the skill files where a compatible agent client can discover them; the client still supplies tools, permissions, authentication, and agent orchestration capabilities.

## Licence and safety notices

The installed skill package includes the Apache License 2.0 and the project's NOTICE, disclaimer, and responsible-use guidance. Keep these files with redistributed copies of the skill. The installer only copies and verifies files; it does not certify the safety, correctness, or legal suitability of any agent deployment. Read [DISCLAIMER.md](../DISCLAIMER.md) and [RESPONSIBLE_USE.md](../RESPONSIBLE_USE.md) before high-consequence use.

## Option 1 — Install from a GitHub checkout or downloaded source ZIP

1. Download the repository ZIP from GitHub, or clone the repository.
2. Extract it and open a terminal in the repository's top-level folder (the folder containing `SKILL.md`).
3. Run:

   ```bash
   python3 install_arep.py
   ```

   By default this installs to `~/.agents/skills/adaptive-research-execution`.

4. Refresh or restart the agent client so it discovers the skill.

To choose another skills directory, pass its **parent** directory with `--target`:

```bash
python3 install_arep.py --target ~/.claude/skills
```

The installer creates `adaptive-research-execution/` beneath that directory. Use the skills directory documented by your agent client; locations differ between clients and operating systems.

## Option 2 — Build and install the verified bundle

From the repository root:

```bash
python3 scripts/package_arep.py
python3 install_arep.py --source dist/adaptive-research-execution-v0.10.0.zip
```

The installer validates the archive layout, manifest inventory, file sizes, and SHA-256 checksums before installing. Substitute the actual versioned ZIP filename if the version changes. You can build to a custom path with `--output`.

## Updating an existing installation

The installer refuses to replace an existing skill by default. To intentionally update it:

```bash
python3 install_arep.py --force
```

The previous installation is moved to a timestamped backup beside the replacement. Delete that backup yourself only after confirming the new skill is discovered and works.

## Requirements and troubleshooting

- Python 3.10 or newer; no third-party Python packages are required.
- The source must contain a valid root `SKILL.md` whose skill name is `adaptive-research-execution`.
- A verified AREP bundle must be built by `scripts/package_arep.py`; arbitrary ZIP files are rejected.
- If the client does not discover the skill, confirm that the chosen target is the client's supported skills directory, that the installed folder contains `SKILL.md` at its root, and restart/refresh the client.
- The installer does not configure credentials, install MCP servers, grant tool permissions, or provide agent-launching infrastructure.

## Package integrity

The bundle uses ZIP CRC checks plus a manifest containing a SHA-256 digest and byte size for every packaged runtime file. The manifest is checked before the staged files are moved into the installation directory. This avoids a large embedded-base64 payload and makes corruption or incomplete transfers detectable.
