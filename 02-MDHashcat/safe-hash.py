#!/usr/bin/env python3

# Password and MD5 Hash Generator
# Author: Kim Källström
# Applied Script - CS26
# For educational purposes only

import secrets
import hashlib

PWD_LGT = 10
NO_PASS = 10

def generate_random_number_string():
    return ''.join(secrets.choice("0123456789")
                   for _ in range(PWD_LGT))

def md5_hash(text):
    return hashlib.md5(text.encode()).hexdigest()

def main():
    for _ in range(NO_PASS):
        password = generate_random_number_string()
        print(md5_hash(password))

if __name__ == "__main__":
    main()
