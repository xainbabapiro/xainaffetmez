import hashlib
import os

def hash_generator():
    os.system("clear")

    veri = input("Metin: ")

    print("\nMD5    :", hashlib.md5(veri.encode()).hexdigest())
    print("SHA1   :", hashlib.sha1(veri.encode()).hexdigest())
    print("SHA256 :", hashlib.sha256(veri.encode()).hexdigest())

    input("\nEnter...")
