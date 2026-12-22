# AV/EDR Malware Detection Test
# Author: Kim Källström
# Applied Script - CS26

import platform
import sys
import hashlib
import time
import tempfile
from pathlib import Path


print("=" * 40)
print("         AV/EDR DETECTION TEST")
print("=" * 40)

# Detect operating system
system = platform.system()

if system == "Windows":
    print("Windows detected. Continuing test...")

elif system == "Linux":
    print("Error: This script requires Windows.")
    sys.exit(1)

elif system == "Darwin":
    print("Error: macOS is not supported.")
    sys.exit(1)

else:
    print(f"Error: Unsupported operating system: {system}")
    sys.exit(1)

# Standard EICAR antivirus test signature
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

# Calculate SHA-256 hash
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()

# Display hash and VirusTotal lookup URL
print(f"[*] EICAR SHA-256: {sha256_hash}")
print(f"[*] VirusTotal: https://www.virustotal.com/gui/file/{sha256_hash}")

# Create a temporary directory for the EICAR test
with tempfile.TemporaryDirectory(prefix="av-edr-test-") as test_dir:

    file_path = Path(test_dir) / "AV-TEST-NOT-DANGEROUS.txt"

    print("\n--- Antivirus Detection Test ---")
    print(f"[*] Test file: {file_path}")

    try:
        # Write EICAR signature to disk
        file_path.write_bytes(eicar_str.encode("utf-8"))
        print("[+] EICAR test file created.")

        # Wait for antivirus response
        print("[*] Waiting for antivirus response...")
        time.sleep(3)

        # Check if the file still exists
        if file_path.exists():

            content = file_path.read_bytes()

            if content == eicar_str.encode("utf-8"):
                print("[!] Test file is still present.")
                print("[!] No removal observed.")

            else:
                print("[!] Test file content has changed.")

        else:
            print("[+] Test file is no longer present.")

    except OSError as error:
        print("[!] File operation failed.")
        print(f"[*] Error details: {error}")

print("[*] Check Windows Defender logs to confirm detection.")
print("[*] Test completed.")
