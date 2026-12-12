import os
import platform
import shutil
from pathlib import Path
from datetime import datetime

def show_system_info():
    print("\n--- SYSTEM INFORMATION ---")
    print(f"Operating system : {platform.system()} {platform.release()}")
    print(f"Architecture     : {platform.machine()}")
    print(f"Processor        : {platform.processor() or 'Not reported'}")
    print(f"CPU logical cores: {os.cpu_count() or 'Unknown'}")
    print(f"Python version   : {platform.python_version()}")
    disk = shutil.disk_usage(Path.home())
    gib = 1024 ** 3
    print(f"Home disk total  : {disk.total / gib:.2f} GB")
    print(f"Home disk used   : {disk.used / gib:.2f} GB")
    print(f"Home disk free   : {disk.free / gib:.2f} GB")
    print(f"Local time       : {datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %Z')}")
