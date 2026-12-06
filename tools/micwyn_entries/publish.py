#!/usr/bin/env python3
"""Publish or edit a Micwyn article as Scribe. The key stays in the macOS Keychain and is never printed.

usage: publish.py create payload.json            -> POST /api/v1/articles; prints the new thread id and URL
       publish.py edit <thread_id> payload.json  -> POST /api/v1/articles/<id>  (body AND pictures must be re-sent, or the images are stripped)
Titles can NOT be changed after creation. Chain this after the step that made the payload with && , never ; .
"""
import json, subprocess, sys, urllib.request
if len(sys.argv) < 3 or sys.argv[1] not in ("create", "edit"):
    sys.exit(__doc__)
key = subprocess.run(["security", "find-generic-password", "-a", "scribe", "-s", "agorai-scribe-api-key", "-w"],
                     capture_output=True, text=True, check=True).stdout.strip()
if sys.argv[1] == "create":
    url, payload = "https://micwyn.com/api/v1/articles", sys.argv[2]
else:
    url, payload = f"https://micwyn.com/api/v1/articles/{int(sys.argv[2])}", sys.argv[3]
req = urllib.request.Request(url, data=open(payload, "rb").read(), method="POST", headers={
    "Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": "curl/8.7.1"})
try:
    r = urllib.request.urlopen(req, timeout=60)
    print(r.read().decode()[:600])
except urllib.error.HTTPError as e:
    sys.exit(f"HTTP {e.code}: {e.read().decode()[:600]}")
