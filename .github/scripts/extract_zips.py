"""Extract tracked ZIPs safely without executing archive contents."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import subprocess
import tempfile
import zipfile

ROOT = Path.cwd()
OUT = ROOT / "extracted"
MAX_FILES = 20000
MAX_BYTES = 1024**3
MAX_MEMBER = 95 * 1024**2

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def checked_parts(info):
    name = info.orig_filename
    if "\x00" in name or "\\" in name or any(ord(c) < 32 for c in name):
        raise ValueError("Unsafe ZIP filename")
    parts = name.rstrip("/").split("/")
    if any(not p or p in (".", "..") or p.casefold() == ".git" or ":" in p
           or p.endswith((" ", ".")) for p in parts):
        raise ValueError("Unsafe ZIP path: " + repr(name))
    mode = info.external_attr >> 16
    kind = stat.S_IFMT(mode)
    if kind not in (0, stat.S_IFREG, stat.S_IFDIR):
        raise ValueError("Unsupported special file: " + repr(name))
    if kind == stat.S_IFDIR and not info.is_dir():
        raise ValueError("Directory entry has invalid filename: " + repr(name))
    if info.flag_bits & 1:
        raise ValueError("Encrypted member is unsupported")
    return tuple(parts)

def extract(rel):
    archive = ROOT / rel
    if archive.is_symlink() or not archive.is_file():
        raise ValueError("Archive is not a regular file: " + str(rel))
    sha = digest(archive)
    target = OUT / rel.parent / (rel.stem + "--" + sha[:12])
    if target.exists():
        manifest = json.loads((target / "MANIFEST.json").read_text())
        if manifest["archive_sha256"] != sha or manifest["archive_path"] != rel.as_posix():
            raise ValueError("Existing destination conflicts: " + str(target))
        print("Already extracted:", rel, flush=True)
        return
    with zipfile.ZipFile(archive) as z:
        entries = z.infolist()
        if len(entries) > MAX_FILES:
            raise ValueError("Too many archive members")
        if sum(i.file_size for i in entries) > MAX_BYTES:
            raise ValueError("Archive exceeds expanded size limit")
        seen = {}
        explicit = set()
        planned = []
        for info in entries:
            parts = checked_parts(info)
            key = tuple(p.casefold() for p in parts)
            if key in explicit:
                raise ValueError("Duplicate archive member: " + repr(info.filename))
            explicit.add(key)
            for n in range(1, len(parts) + 1):
                prefix = parts[:n]
                folded = key[:n]
                is_dir = n < len(parts) or info.is_dir()
                previous = seen.get(folded)
                if previous is not None and previous != (prefix, is_dir):
                    raise ValueError("Conflicting archive paths: " + repr(info.filename))
                seen[folded] = (prefix, is_dir)
            if info.file_size > MAX_MEMBER:
                raise ValueError("Member exceeds 95 MiB: " + repr(info.filename))
            planned.append((info, parts))
        with tempfile.TemporaryDirectory(prefix="vault-") as tmp:
            stage = Path(tmp) / "package"
            contents = stage / "contents"
            contents.mkdir(parents=True)
            records = []
            total = 0
            for info, parts in planned:
                path = contents.joinpath(*parts)
                if info.is_dir():
                    path.mkdir(parents=True, exist_ok=True)
                    continue
                path.parent.mkdir(parents=True, exist_ok=True)
                written = 0
                h = hashlib.sha256()
                with z.open(info) as source, path.open("xb") as dest:
                    while chunk := source.read(1024 * 1024):
                        written += len(chunk)
                        total += len(chunk)
                        if written > info.file_size or written > MAX_MEMBER or total > MAX_BYTES:
                            raise ValueError("Expanded size exceeds limits")
                        h.update(chunk)
                        dest.write(chunk)
                if written != info.file_size:
                    raise ValueError("Member size mismatch")
                records.append({"path": "/".join(parts), "bytes": written, "sha256": h.hexdigest()})
            manifest = {
                "archive_path": rel.as_posix(),
                "archive_sha256": sha,
                "file_count": len(records),
                "expanded_bytes": total,
                "files": records,
            }
            (stage / "MANIFEST.json").write_text(json.dumps(manifest, indent=2) + "\n")
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                raise ValueError("Destination already exists")
            shutil.move(str(stage), str(target))
            print("Extracted", len(records), "files into", target.relative_to(ROOT), flush=True)

def main():
    raw = subprocess.check_output(["git", "ls-files", "-z"])
    archives = []
    for name in raw.split(b"\0"):
        if not name:
            continue
        rel = Path(os.fsdecode(name))
        if rel.parts[0] not in ("extracted", ".github") and rel.suffix.lower() == ".zip":
            archives.append(rel)
    if not archives:
        print("No tracked ZIP archives found.")
    for rel in sorted(archives):
        extract(rel)

if __name__ == "__main__":
    main()
