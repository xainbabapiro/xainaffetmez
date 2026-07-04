import random
import string
import os

def password_generator():
    os.system("clear")

    uzunluk = int(input("Şifre uzunluğu: "))

    karakterler = string.ascii_letters + string.digits + "!@#$%^&*"

    sifre = "".join(random.choice(karakterler) for _ in range(uzunluk))

    print("\nŞifre:")
    print(sifre)

    input("\nEnter...")
