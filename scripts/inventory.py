"""Read-only local inventory. Output is JSON, and duplicate groups are leads only."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import stat
import sys


def identity(s):
    return s.st_dev, s.st_ino


def version(s):
    return identity(s), s.st_size, s.st_mtime_ns, s.st_ctime_ns


def placeholder(s):
    # SF_DATALESS on macOS, and offline/recall-on-access attributes on Windows.
    return bool(getattr(s, "st_flags", 0) & 0x40000000 or
                getattr(s, "st_file_attributes", 0) & 0x441000)


def redirect(s):
    return stat.S_ISLNK(s.st_mode) or bool(getattr(s, "st_file_attributes", 0) & 0x400)


def protected(path):
    parts = {p.casefold() for p in path.parts}
    return bool(parts.intersection({".git", ".trash", "node_modules", "cloudstorage",
                                    "mobile documents", "photobooth library",
                                    "photo booth library", "caches", "$recycle.bin",
                                    "appdata", ".thunderbird", ".mozilla", "windowsapps",
                                    "outlook files", "dropbox", "google drive", "icloud drive",
                                    "nextcloud", "icloud~com~apple~clouddocs", ".local"}) or
                any(p.endswith((".photoslibrary", ".photobooth", ".musiclibrary",
                                ".app", ".framework", ".bundle")) for p in parts) or
                any(p.startswith("onedrive") for p in parts) or
                any(pair in path.as_posix().casefold() for pair in
                    ("/library/mail/", "/library/messages/", "/library/containers/",
                     "/library/application support/", "/library/group containers/",
                     "/library/mobile documents/", "/.config/", "/.cache/")))


def digest(path, expected):
    current = path.lstat()
    if redirect(current) or placeholder(current) or version(current) != expected or path.resolve() != path:
        raise ValueError("changed before hashing")
    h = hashlib.sha256()
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    with os.fdopen(fd, "rb") as stream:
        if version(os.fstat(fd)) != expected:
            raise ValueError("file replaced")
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
        if version(os.fstat(fd)) != expected or version(path.lstat()) != expected:
            raise ValueError("changed while hashing")
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", type=Path, nargs="+", help="directories or files to inspect")
    parser.add_argument("--duplicates", action="store_true", help="hash eligible same-size files")
    parser.add_argument("--details", action="store_true", help="include duplicate and error paths")
    parser.add_argument("--metadata-only", type=Path, action="append", default=[], metavar="PATH",
                        help="inventory this subtree without hashing its contents (repeatable)")
    parser.add_argument("--entries", action="store_true",
                        help="stream JSON lines for every entry and a final summary, including private paths")
    args = parser.parse_args()
    exclusions = [path.expanduser().resolve() for path in args.metadata_only]
    totals = Counter(files=0, directories=0, logical_bytes=0, allocated_bytes=0,
                     candidate_groups=0, extra_copies=0, extra_logical_bytes=0, errors=0)
    details, errors = [], []
    seen = set()
    sizes = defaultdict(list)

    def entry(p, kind, s):
        if args.entries:
            print(json.dumps(dict(path=str(p), kind=kind, bytes=s.st_size,
                                  modified_ns=s.st_mtime_ns, placeholder=placeholder(s),
                                  allocated_bytes=(s.st_blocks * 512
                                                   if getattr(s, "st_blocks", None) is not None else None))))

    def problem(path, exc):
        totals["errors"] += 1
        if args.details or args.entries:
            errors.append([str(path), str(exc)])

    def walk(p, device=None):
        try:
            s = p.lstat()
            if redirect(s):
                entry(p, "link_or_reparse_point", s)
                totals["links_or_reparse_points_skipped"] += 1
                return
            if device is not None and s.st_dev != device:
                entry(p, "other_volume", s)
                totals["other_volumes_skipped"] += 1
                return
            key = identity(s) if s.st_ino else ("path", p)
            if key in seen:
                entry(p, "already_counted", s)
                totals["overlapping_or_linked_entries"] += 1
                return
            seen.add(key)
            if stat.S_ISDIR(s.st_mode):
                entry(p, "directory", s)
                totals["directories"] += 1
                if placeholder(s):
                    totals["placeholder_directories_skipped"] += 1
                    return
                with os.scandir(p) as entries:
                    for child in entries:
                        walk(Path(child.path), s.st_dev)
            elif stat.S_ISREG(s.st_mode):
                entry(p, "file", s)
                totals["files"] += 1
                totals["logical_bytes"] += s.st_size
                if getattr(s, "st_blocks", None) is not None:
                    totals["allocated_bytes"] += s.st_blocks * 512
                else:
                    totals["unknown_allocations"] += 1
                if placeholder(s):
                    totals["online_only_files"] += 1
                elif args.duplicates and s.st_size:
                    if (s.st_nlink != 1 or not s.st_ino or protected(p) or
                            any(p.is_relative_to(x) for x in exclusions)):
                        totals["excluded_from_hashing"] += 1
                    else:
                        sizes[s.st_size].append((p, version(s)))
            else:
                entry(p, "special", s)
                totals["special_entries_skipped"] += 1
        except (OSError, ValueError, RuntimeError) as exc:
            problem(p, exc)

    for root in args.roots:
        p = root.expanduser().absolute()
        try:
            # Canonicalize parent aliases such as /tmp while skipping a symlink root.
            walk(p.parent.resolve(strict=True) / p.name)
        except (OSError, RuntimeError) as exc:
            problem(p, exc)

    for size, candidates in sorted(sizes.items(), reverse=True):
        if len(candidates) < 2:
            continue
        matches = defaultdict(list)
        for p, expected in candidates:
            try:
                matches[digest(p, expected)].append(str(p))
            except (OSError, ValueError, RuntimeError) as exc:
                problem(p, exc)
        for sha, paths in matches.items():
            if len(paths) < 2:
                continue
            totals["candidate_groups"] += 1
            totals["extra_copies"] += len(paths) - 1
            totals["extra_logical_bytes"] += size * (len(paths) - 1)
            if args.details:
                details.append(dict(sha256=sha, bytes_each=size, paths=sorted(paths)))
    if totals["unknown_allocations"]:
        totals["allocated_bytes"] = None
    result = dict(totals=totals, duplicate_scan=args.duplicates, complete=not totals["errors"])
    if args.details:
        result.update(candidates=details, errors=errors)
    if args.entries:
        result.update(kind="summary", errors=errors)
    print(json.dumps(result, indent=None if args.entries else 2))
    return 1 if totals["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
