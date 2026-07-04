import os
from modules.system import system_info
from modules.network import network_tools
from modules.password import password_generator
from modules.hash import hash_generator
from modules.about import about
def banner():
    os.system("clear")
    print("""
██╗  ██╗ █████╗ ██╗███╗   ██╗
╚██╗██╔╝██╔══██╗██║████╗  ██║
 ╚███╔╝ ███████║██║██╔██╗ ██║
 ██╔██╗ ██╔══██║██║██║╚██╗██║
██╔╝ ██╗██║  ██║██║██║ ╚████║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝

        XAIN TOOL v1.0
""")

while True:
    banner()

    print("[01] System Information")
    print("[02] Network Tools")
    print("[03] Password Generator")
    print("[04] Hash Generator")
    print("[05] About")
    print("[00] Exit")

    secim = input("\nSelect > ")

    if secim == "1" or secim == "01":
        system_info()
    
    elif secim == "2" or secim == "02":
        network_tools()

    elif secim == "3" or secim == "03":
        password_generator()

    elif secim == "4" or secim == "04":
        hash_generator()

    elif secim == "5" or secim == "05":
        about()

    elif secim == "0" or secim == "00":
        print("Good Bye.")
        break

    else:
        input("\nGeçersiz seçim!\n\nEnter'a bas...")
