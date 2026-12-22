# AV/EDR Malware Detection Test
# Author: Kim Källström
# Applied Script - CS26

import platform
import sys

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