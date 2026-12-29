---
name: verify-lamp
description: Launch lamp, drive it like a user, and keep proof after cleanup.
---

# Verify lamp

Read `features/README.md` before driving.

## Launch

Run `python3 -m http.server 8765`.

## Health check

GET `/` returns 200 and the title Lamp.

## Drive

Click `#toggle`.

## Evidence

Save notes under `/tmp/lamp-evidence/`.

## Cleanup

Stop the server this run started. Keep the evidence.
