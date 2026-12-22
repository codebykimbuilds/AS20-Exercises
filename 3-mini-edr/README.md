# \# AV/EDR Detection Testing

# 

# A Python and PowerShell project developed as part of the \*\*Applied Script course at Frans Schartaus Handelsinstitut\*\*.

# 

# \## Overview

# 

# This exercise demonstrates how antivirus software detects and handles the standardized EICAR antivirus test file in a Windows environment.

# 

# \## Features

# 

# \- Operating system validation

# \- SHA-256 hash calculation

# \- VirusTotal hash lookup URL

# \- EICAR test file generation

# \- Antivirus response testing

# \- Exception handling

# \- Windows Defender event collection

# 

# \## Requirements

# 

# \- Windows 10 or Windows 11

# \- Python 3

# \- PowerShell

# \- Active Microsoft Defender Antivirus

# 

# \## Usage

# 

# Run the antivirus detection test:

# 

# ```powershell

# python av-test.py

# ```

# 

# Retrieve Windows Defender telemetry:

# 

# ```powershell

# .\\get-telemetry.ps1

# ```

# 

# \## Test Results

# 

# The EICAR test file was successfully detected and quarantined by Microsoft Defender Antivirus on December 22, 2026.

# 

# | Property | Result |

# |---|---|

# | Threat name | Virus:DOS/EICAR\_Test\_File |

# | Threat ID | 2147519003 |

# | Severity | Severe |

# | Detection source | Real-Time Protection |

# | Detection event | 1116 |

# | Remediation event | 1117 |

# | Action | Quarantine |

# | Action status | No additional actions required |

# | Error code | 0x00000000 |

# | Time between logged detection and remediation | 5 seconds |

# 

# \## SHA-256 Indicator

# 

# ```text

# 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f

# ```

# 

# \[View hash on VirusTotal](https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f)

# 

# \## Screenshot

# 

# !\[AV Testing and Defender Telemetry](dump.png)

# 

# \## Security Reflection

# 

# This exercise demonstrates the importance of real-time antivirus protection, security telemetry and incident verification.

# 

# Windows Defender detected the EICAR signature and successfully quarantined the test file. PowerShell was used to verify both the detection and remediation events.

# 

# \## Disclaimer

# 

# This project uses the harmless EICAR antivirus test signature and is intended for educational purposes only.

# 

# \## Author

# 

# Kim Källström

# 

# IT and Cybersecurity Specialist Student  

# Frans Schartaus Handelsinstitut

