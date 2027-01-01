#!/usr/bin/env python3
"""Sends FILE to the storage link of the newest `vidiq_video_upload` answer in this conversation, so that nobody has to copy the link: upload_last.py FILE"""
import sys, re, glob, os, subprocess
f = os.path.abspath(sys.argv[1]); t = max(glob.glob('/root/.claude/projects/*/*.jsonl'), key=os.path.getmtime); s = open(t, errors='ignore').read()[-3000000:]
L = [m for m in re.finditer(r"vidiq-upload' '([^']+)' '(\d+)' '(https://storage\.googleapis\.com/[^']+)'", s) if m.group(1) == f]
if not L:
    raise SystemExit('no link for this file yet: call vidiq_video_upload with localFile first')
u = re.sub(r'\\+(?=00)', r'\\', L[-1].group(3))
raise SystemExit(subprocess.run(['bash', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'upload.sh'), f, u]).returncode)
