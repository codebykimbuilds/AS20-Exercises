# AV/EDR Malware Detection Test
# Author: Kim Källström
# Applied Script - CS26

import platform
import sys
import hashlib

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