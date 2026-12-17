# File Hasher

A Python script that calculates SHA-256 hashes for files
and shows how changing one character changes the hash.

## Legal and Ethical Note

Scanning or attacking systems you do not own, or do not have
written permission to test, is illegal. This tool only
monitors my own test folder.

## What it does
Calculates the SHA-256 hash of every file in test_folder.
Files are read in binary mode, in 4096-byte chunks.
A missing or unreadable file prints a message instead of crashing.

## How to run
python hash_files.py

## Demo: changing one character
I changed one character in c.txt. Only its hash changed:

| Version | SHA-256 of c.txt |
|---|---|
| Before | 674d84200ccdd80bd60e7a7174eeae559fdf60c99e4d16247903d71ce96fc6f7 |
| After | 4b66db72d60f68b59425f97483799a59673beab09609f315442142c65174eb77 |

The other four files kept the same hashes.

## Verification
My results match the Windows tool:
certutil -hashfile test_folder\b.txt SHA256

## Setup
Unzip test_folder.zip first, so that the test_folder/ folder is
next to hash_files.py. Then run: python hash_files.py
