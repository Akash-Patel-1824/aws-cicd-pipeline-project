import os
import platform
from datetime import datetime

print("=" * 45)
print("       AWS CI/CD PIPELINE REPORT")
print("=" * 45)

print("Project       : AWS CI/CD Pipeline")
print("Platform      :", platform.system())
print("Python Version:", platform.python_version())
print("Build Time    :", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

print("-" * 45)

# Check project files
files = ["index.html", "Jenkinsfile"]

for file in files:
    if os.path.exists(file):
        print("[SUCCESS] Found:", file)
    else:
        print("[FAILED] Missing:", file)
        raise SystemExit(1)

print("-" * 45)
print("Build Status  : SUCCESS")
print("Deployment    : Ready for Jenkins")
print("=" * 45)
