#!/usr/bin/env python3
"""Build the Windows folder/zip of the dictation program.
usage: package.py <whisper-bin-x64 Release dir> <out dir> [model.bin]
Without a model the folder is zipped (small); start.bat downloads the model on first run."""
import sys, shutil, pathlib
rel, out = map(pathlib.Path, sys.argv[1:3]); model = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else None
here = pathlib.Path(__file__).parent
d = out / "haklada"
if d.exists(): shutil.rmtree(d)
(d / "engine").mkdir(parents=True); (d / "models").mkdir()
for f in ["whisper-server.exe", "whisper.dll", "ggml.dll", "ggml-base.dll", "ggml-cpu.dll"]:
    shutil.copy(rel / f, d / "engine" / f)
shutil.copytree(here / "public", d / "public")
shutil.copy(here / "start.bat", d / "start.bat")
shutil.copy(here / "קרא אותי.txt", d / "קרא אותי.txt")
if model: shutil.copy(model, d / "models" / "model.bin")
else: print(shutil.make_archive(str(out / "haklada"), "zip", out, "haklada"))
print(d, sum(p.stat().st_size for p in d.rglob("*") if p.is_file()) // 2**20, "MB")
