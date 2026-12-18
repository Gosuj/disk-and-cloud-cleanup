---
name: disk-and-cloud-cleanup
description: Audit disk usage on Windows, macOS and Linux, clean old downloads and project artifacts, organize local and synced folders, offload projects, verify duplicates, and measure space reclaimed. Use for storage cleanup and safe deduplication, including personal and work accounts on OneDrive, iCloud Drive, Google Drive or Dropbox. Source refactoring is a separate task.
---

# Disk and cloud cleanup

Leave a system where each file has a sensible home, obsolete material is gone, and real work still runs. Search the little stuff as thoroughly as the large files. A tidy root hiding an unsorted archive is unfinished work.

For a full cleanup, carry the job from discovery through organization, removal and verification. A request to find junk calls for a read-only audit. For cleanup, act on clearly authorized items and ask about uncertain ones in a short batch with paths, sizes, tradeoffs and a recommendation. Carry forward approvals within this job, including exclusions. Prior runs grant no permission to delete, upload, uninstall, or empty Trash.

## Cover the whole requested area

- Identify the host OS, user, storage volumes, sync roots and accounts. Read the relevant section of [platform checks](references/platforms.md) for local access, links, app integrations and recovery. Resolve aliases, redirected folders and stale sync roots. Keep work and personal data separate. Record free bytes on the same volume before the first change, visible root counts, and what is already in Trash or the Recycle Bin. If an item moves between volumes, measure both sides.
- Walk each in-scope root recursively, including hidden entries and nested folders. Inventory every accessible entry before filtering. Use no minimum size, age or top-N cutoff. Account for inaccessible, provider-managed, mounted, linked and changing paths separately. Reconcile overlapping roots once.
- Work in two directions. Review what occupies the most space, then group even tiny items by parent, purpose, age and file type. Look for clusters of loose exports, copies with suffixes, leftover settings, empty folders, repeated previews and abandoned work across projects. Inspect contents when names are inconclusive. Use the minimum necessary for sensitive data.
- Inspect downloads, desktop clutter, personal temp, spreadsheets and exports, old media, prototypes, mockups, screen recordings, installers, build and test output, caches, stale checkouts and retired tools. Treat each similarly named temp directory separately. A package's internal Temp may contain required configuration.
- For a read-only local scan, use the bundled Python helper or the native tools in the platform guide. Start with metadata. Only hash files confirmed local, excluding any custom sync roots and app stores with `--metadata-only PATH`. Keep output with filenames private and outside the scanned roots. Check coverage errors and skipped files. Never treat an access denial as an empty folder.
- For protected locations, check actual access from the process doing the scan. If needed, request the missing access, then retest in a fresh authorized process. Continue elsewhere meanwhile. Inventory email, chat, photo libraries and device backups by metadata first. Avoid reading correspondence. Use app-supported storage controls for managed libraries. Identical attachments may belong to separate conversations.

## Give each item a home

Start with the user's existing structure. A project’s source, drafts, exports and assets can belong together without all going inside its deployable tree. Keep a business flyer with that business, a workflow with its tool and job, and test evidence with the relevant project. Consolidate related folders without flattening independent histories. Avoid generic catch-all folders. Keep the top level for real projects, deliberate categories and app-required paths.

Organize inside the destination folders too. Review mixed-purpose folders, unnamed exports and leftover fragments. Preserve useful filenames and version distinctions. For cloud accounts, apply the same depth to each authorized account, including subfolders. Flag a misplaced work or personal document before moving it across an account boundary.

## Remove waste without breaking dependencies

- Separate regenerable waste from unique work. Remove confirmed redundant copies, abandoned outputs, safe temporary material and dead folder shells when authorized. Offload useful inactive projects to the intended account. Keep an explicit reason for anything held back.
- Inspect Git status including ignored files, worktree registrations, stashes, local commits, nested repos and live upstream state. Check running processes, launch jobs, imports, build and deploy rules, asset paths, dashboard links, sync configuration and symlinks. An empty worktree parent and a second checkout need different handling. A clean clone can still have a local key, database or configuration. Keep unknown keys private. Leave active paths stable unless the requested migration includes repairing and testing their callers.
- Check whether a project serves a live site, installed app or scheduled workflow. Duplicate copies can be necessary at different public URLs or build paths. Keep required copies. Don't infer safety from Git ignore rules, age, size or a matching filename alone.
- For an explicitly retired app, check helpers, login items, background jobs, integrations, aliases and residual data. Preserve shared components and user work. Verify what actually stopped or disappeared. Do not quit an app in use.

## Execute bounded changes

Keep a private manifest of original paths, destinations or surviving copies, sizes, identities, checksums when applicable, action and verification. Recheck for changes and open files immediately before acting. Skip collisions or concurrent edits. Use reversible moves in small batches. Restore the affected batch if verification fails.

- **Duplicates.** Narrow by size, compare SHA-256, then compare bytes again against the chosen survivor. Distinguish independent copies from hard links, snapshots and copy-on-write clones. Prefer a referenced, named, unnumbered or final copy. Check metadata, tags, sidecars, sharing and distinct roles. Reopen or hash the survivor and confirm the distinct content set is unchanged. Remove only folders emptied by the batch when safe.
- **Cloud organization.** Inspect sharing on ancestors, items and descendants. Preserve managed paths, shortcuts, shared links and external automation. Rebaseline after concurrent user changes. Move within the verified account without overwriting. A synced deletion propagates. Use the provider's recovery mechanism for approved cloud deletions and leave its recycle bin alone unless explicitly requested. Restore the original online-only state of files fetched for comparison.
- **Offload.** Preserve hidden files, Git history, local edits, nested data, permissions and links. Encrypt sensitive archives before upload and store a generated password in the approved 1Password vault. Keep secrets out of logs. Test extraction or mounting, compare the manifest, and check repository integrity. Verify server availability and a fresh download against the original before removing a sole local source. A syncing badge overrides an optimistic upload flag. If verification is incomplete, retain originals. Use provider eviction to free a verified local cache while preserving the cloud file.
- **Trash and Recycle Bin.** Prefer a recoverable batch preserving relative paths. Empty a bin only on explicit instruction covering its contents. A request to clear a particular batch does not authorize clearing unrelated items. Measure immediately before and after. Verify the bin and recheck free space on the same volume.

## Prove the outcome

Rescan the full scope after the changes. Check for leftover clutter, redundant nesting, new empty shells, stranded files and stale links. Reconcile the original inventory against retained paths, intentional removals and new arrivals. Address safe leftovers now. Flag each unresolved group with its location, reason and next decision. Check cloud state, critical links, unchanged Git work and real affected workflows. Run relevant tests or render a representative deliverable in disposable space. State what was not exercised.

Give a short before/after table and a private, filterable receipt. Separate actual local free-space change, Trash allocation, local cloud-cache eviction and remote deletions. Don't add a component again if it is already included in a measured interval. Report counts of distinct copies retained, pending transfers, protected exceptions and recovery locations. Discard scratch inventories and one-off scripts after verification. Keep only the useful receipt and recovery records in the user’s workspace.

Use [the outcome format](references/outcome.md) for the final accounting.
