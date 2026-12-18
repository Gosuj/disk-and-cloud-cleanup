# Platform checks

Start from the actual user profile, volume and sync configuration. On a remote machine, in a container or under WSL, establish which OS owns the files and recycle mechanism before taking action.

## Read-only helper

Run from the installed skill directory with Python 3.9 or newer. Pass the real folders in scope. The examples assume ordinary local Downloads. Check redirections first.

**Windows PowerShell**
```powershell
py -3 -B scripts/inventory.py (Join-Path $HOME 'Downloads') --duplicates --details
```

**macOS or Linux**
```sh
python3 -B scripts/inventory.py "$HOME/Downloads" --duplicates --details
```

For full coverage, add `--entries` and stream the JSON lines to a private location outside the scan. Group the rows by folder and type, including empty folders and zero-byte files. The last row contains totals and any access errors. Without `--duplicates`, the scan uses metadata only. Supply `--metadata-only PATH` for each custom synced or managed subtree within an otherwise local scan. For cloud mounts whose listings trigger downloads, use provider metadata instead. Keep returned paths out of public logs. A missing or denied root is a partial result. Counts of links, placeholders, protected paths, unknown allocation and skipped volumes explain gaps. Duplicate groups are candidates, never a deletion manifest. Recheck identity, contents and dependencies before any move.

## Windows

- Resolve Known Folder redirection and OneDrive account roots. Compare free bytes with `Get-Volume` or `Get-PSDrive -PSProvider FileSystem` on the same drive. Use `Get-ChildItem -LiteralPath` for scoped inspection. Avoid following junctions, symlinks and cloud reparse points or hydrating online-only content.
- Check open handles, services, scheduled tasks, startup entries and package ownership. Use registered uninstallers for retired apps. Keep Windows Installer, component stores, Outlook data files and application databases intact.
- Prefer Explorer's Recycle Bin or a recycle-aware API. Verify recovery support on removable, network and redirected drives. PowerShell permanent removal bypasses the bin. Check the scope of each drive's bin before an authorized purge.

## macOS

- Check free bytes on the Data volume with `df -k`. Account for APFS clones, snapshots and shared capacity. Verify Finder aliases, symlinks and actual provider roots in `~/Library/CloudStorage`. A stale account folder can look like the live one.
- Check launch agents, background items, login items, installed app bundles and open paths. Read protected storage only after permission works from the scanning process. Use Finder or the native Trash utility when supported. Verify empty state in Finder and the filesystem when accessible.
- For cloud items, inspect provider metadata and Finder badges. An uploaded flag can coexist with a syncing badge. If identities change after sync, verify the new location and integrity before relying on it.

## Linux

- Resolve XDG user folders and actual mounts with `xdg-user-dir`, `findmnt` and `df -B1` where available. Treat bind mounts, network filesystems, FUSE sync clients and container overlays as separate scopes. Avoid traversing virtual system trees.
- Check systemd user services and timers, cron, desktop autostart, package ownership and open paths. Leave package databases, shared runtimes and container volumes alone unless covered by the request.
- On a desktop, use recoverable moves such as `gio trash` and inspect the relevant per-volume trash. On a headless machine or unsupported mount, use an authorized same-volume holding folder with a restore map. Report it as staged space.

## Provider boundary

Never assume one provider's buttons, sharing model, eviction behavior or deletion recovery applies to another. Identify the actual account, owner and scope. Verify online-only state separately from sync completion. Keep both sides when a provider is paused, conflicted or still transferring.
