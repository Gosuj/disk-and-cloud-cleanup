# Disk and Cloud Cleanup

An agent skill for organizing files and reclaiming storage on Windows, macOS and Linux. It covers local folders and synced drives, including OneDrive, iCloud Drive, Google Drive and Dropbox.

It looks for small files as well as large ones, sorts loose files by project and purpose, and checks what depends on a file before recommending removal. Two identical images can still be needed at different website paths.

## Install

Run the command for your agent in a terminal with Git installed.

**Codex**

```sh
git clone https://github.com/Gosuj/disk-and-cloud-cleanup.git "$HOME/.codex/skills/disk-and-cloud-cleanup"
```

**Claude Code**

```sh
git clone https://github.com/Gosuj/disk-and-cloud-cleanup.git "$HOME/.claude/skills/disk-and-cloud-cleanup"
```

## Start with an audit

Open a new agent session and try this prompt.

> Use disk-and-cloud-cleanup to audit my Downloads folder. Include hidden files, tiny files and empty folders. Group related items, flag exact duplicates, and show what you would keep, move or remove and why. Leave everything unchanged.

For Codex, you can also invoke `$disk-and-cloud-cleanup` directly. When you're ready to organize files, specify the folders and actions you approve. Ask for a before-and-after receipt and a list of anything the agent couldn't check.

## What runs

- [SKILL.md](SKILL.md) guides the agent through inventory, organization, cleanup and verification. The agent uses the permissions and tools available in your environment.
- The optional [Python inventory helper](scripts/inventory.py) is read-only. It runs locally with Python 3.9+ and the standard library. Duplicate matches are candidates for review.
- [Platform checks](references/platforms.md) cover local storage, synced files and recovery. The [receipt guide](references/outcome.md) explains how to measure actual space reclaimed.

**Cloud deletions can propagate across devices.** Keep work and personal accounts separate. Check sharing and make sure an archive can be restored before removing its only local source. Keep inventories private because filenames can contain sensitive information.
