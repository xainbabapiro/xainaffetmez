import os
import platform
import socket

def system_info():
    os.system("clear")

    print("=" * 40)
    print("        XAIN SYSTEM INFORMATION")
    print("=" * 40)

    print(f"System      : {platform.system()}")
    print(f"Release     : {platform.release()}")
    print(f"Version     : {platform.version()}")
    print(f"Machine     : {platform.machine()}")
    print(f"Processor   : {platform.processor()}")
    print(f"Hostname    : {socket.gethostname()}")

    try:
        ip = socket.gethostbyname(socket.gethostname())
    except:
        ip = "Unknown"

    print(f"Local IP    : {ip}")

    print("=" * 40)
    input("\nPress Enter to return...")
