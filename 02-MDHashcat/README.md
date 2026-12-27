
# Exercise 2 - MD5 Hashcat

Applied Script (20p) - CS26
Frans Schartaus Handelsinstitut

## Overview

This project demonstrates password generation, MD5 hashing
and password recovery using Hashcat in a controlled lab
environment.

The purpose is to understand password security, hash
functions and the limitations of weak hashing algorithms.

## Requirements

- Kali Linux
- Python 3
- Bash
- Hashcat
- OpenCL

## Project Files

- `safe-hash.py` - Random password and MD5 hash generator.
- `crack-hash.sh` - Hashcat automation script.
- `my_passwords.txt` - Contains 10 generated MD5 hashes.
- `screenshots/` - Test results and documentation.

## Password Policy

- Password length: 10 characters
- Character set: Numeric digits (0-9)
- Password generation: Python secrets module
- Number of passwords: 10
- Hash algorithm: MD5
- Possible combinations: 10,000,000,000

This password policy is intended for educational
purposes only.

## Usage

Make the scripts executable:

```bash
chmod +x safe-hash.py crack-hash.sh
```

Generate a new set of test hashes:

```bash
./safe-hash.py > my_passwords.txt
```

Note: This replaces the existing hash file.

The Hashcat script accepts a hash file and a mask
as arguments, as described in the course instructions.

## Hashcat Benchmark

The MD5 benchmark was performed in a Kali Linux
virtual machine using Hashcat v7.1.2.

- CPU: Intel Core i7-10850H
- Backend: OpenCL (PoCL)
- Hash mode: 0 (MD5)
- Benchmark speed: 453.2 MH/s

![Hashcat Benchmark](screenshots/benchmark.png)

## Test Results

- Generated hashes: 10
- Recovered passwords: 10/10
- Recovery rate: 100%
- Execution time: Approximately 33 seconds

![Hashcat Test](screenshots/hashcat-test.png)

## Crack Challenge

Pending collaboration with a classmate.

## Security Reflection

The exercise demonstrates that even randomly generated
numeric passwords can be vulnerable when stored using
a fast hashing algorithm such as MD5.

The secrets module provides cryptographically secure
randomness, unlike the standard random module.

However, secure password generation does not compensate
for an insecure password hashing algorithm.

Modern password storage should use salted password
hashing algorithms such as Argon2id or bcrypt.

## Learning Objectives

- Python scripting
- Bash scripting
- Password generation
- Cryptographic hashing
- Password security
- Hashcat and OpenCL
- Git and GitHub collaboration

## Disclaimer

This project is intended for educational purposes
and authorized lab environments only.

## Author

Kim Källström

IT and Cybersecurity Specialist Student

Frans Schartaus Handelsinstitut


## Crack Challenge - Completed by Elliot Bagge

I successfully cracked all 10 MD5 hashes using Hashcat.

- Challenger: Elliot Bagge
- Date: 2026-12-27
- Hash algorithm: MD5
- Attack method: Mask attack
- Password length: 10 numeric digits
- Result: 10/10 hashes recovered (100%)
- Execution time: Approximately 26 seconds

### Proof of successful cracking

![Hashcat proof - 10 of 10 hashes cracked](pwned.png)

### Victory Signature

**PWNED by Elliot Bagge - 10/10 MD5 hashes cracked!**
