# Week 9 assignment - extra cells. Paste each "# %%" block into its own Jupyter cell
# (or run in VS Code) AFTER running the LMS code, then screenshot the output.
from pathlib import Path
from datetime import datetime
from collections import Counter

skip_dirs = {"site-packages", ".venv", "venv", "env",
             "node_modules", ".git", ".cache", "__pycache__"}

def walk(root, exts=None):
    for p in Path(root).rglob("*"):
        try:
            if not p.is_file():
                continue
        except OSError:
            continue
        if skip_dirs.intersection(p.parts):
            continue
        if p.name.startswith("~$") or p.name.startswith("."):
            continue
        if exts is None or p.suffix.lower() in exts:
            yield p

# %% Q2 - How many Word documents are in Documents?
docs = Path.home() / "Documents"
word_files = list(walk(docs, {".doc", ".docx"}))
print(f"Word documents in {docs}: {len(word_files)}")
for p in word_files:
    print("  ", p)

# %% Q3 - Metadata of (up to) 5 Word files
for p in word_files[:5]:
    s = p.stat()
    print(f"\n{p.name}")
    print(f"   Path:          {p}")
    print(f"   Size:          {s.st_size:,} bytes")
    print(f"   Last modified: {datetime.fromtimestamp(s.st_mtime):%Y-%m-%d %H:%M:%S}")
    print(f"   Created:       {datetime.fromtimestamp(s.st_ctime):%Y-%m-%d %H:%M:%S}")
    print(f"   Extension:     {p.suffix.lower()}")
    print(f"   Is file?       {p.is_file()}")
    print(f"   Is absolute?   {p.is_absolute()}")

# %% Q4 - Most common file type in Downloads
downloads = Path.home() / "Downloads"
types = Counter(p.suffix.lower() or "(no ext)" for p in downloads.rglob("*") if p.is_file())
print("Top file types in Downloads:")
for ext, n in types.most_common(10):
    print(f"   {ext:10} {n}")
print(f"\nMost common: {types.most_common(1)[0]}")

# %% Q5 - All Python files on the computer (drive C:)
py_files = list(walk("C:/", {".py"}))
print(f"Python files on C:\\ : {len(py_files)}")
by_place = Counter(str(Path(*p.parts[:4])) for p in py_files)
for place, n in by_place.most_common():
    print(f"   {n:5}  {place}")
print()
for p in py_files:
    print(p)
