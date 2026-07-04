import socket
import os

def network_tools():
    os.system("clear")
    print("===== NETWORK INFO =====\n")

    try:
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)

        print("Hostname :", hostname)
        print("Local IP :", ip)
    except:
        print("IP alınamadı.")

    input("\nEnter...")
