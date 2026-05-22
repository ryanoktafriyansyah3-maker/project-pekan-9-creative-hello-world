import time
import random
from datetime import datetime

def garis():
    print("=" * 60)

def ketik(teks, delay=0.03):
    for huruf in teks:
        print(huruf, end="", flush=True)
        time.sleep(delay)
    print()

def loading(teks):
    print(teks, end="")
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.4)
    print(" selesai!")

def tampilkan_banner():
    banner = r"""
     _   _      _ _        __        __         _     _
    | | | | ___| | | ___   \ \      / /__  _ __| | __| |
    | |_| |/ _ \ | |/ _ \   \ \ /\ / / _ \| '__| |/ _` |
    |  _  |  __/ | | (_) |   \ V  V / (_) | |  | | (_| |
    |_| |_|\___|_|_|\___/     \_/\_/ \___/|_|  |_|\__,_|

              Creative Project Pekan 9
    """
    print(banner)

def main():
    quotes = [
        "Setiap programmer hebat pernah memulai dari Hello World.",
        "Kode sederhana hari ini bisa menjadi project besar di masa depan.",
        "Error bukan kegagalan, tapi bagian dari proses belajar.",
        "Commit kecil hari ini adalah langkah awal menuju portfolio GitHub.",
        "Belajar coding bukan tentang cepat, tapi tentang konsisten."
    ]

    garis()
    tampilkan_banner()
    garis()

    nama = input("Masukkan nama Anda: ")

    if nama.strip() == "":
        nama = "Mahasiswa"

    loading("Menjalankan program")

    waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    quote = random.choice(quotes)

    garis()
    ketik(f"Halo, {nama}!")
    ketik("Selamat datang di project Creative Hello World.")
    ketik("Program ini dibuat menggunakan Google Colab.")
    ketik("Source code ini siap di-commit dan di-push ke GitHub.")
    garis()

    print(f"Nama Pengguna : {nama}")
    print(f"Waktu Akses   : {waktu}")
    print(f"Output        : Hello World dari Google Colab menuju GitHub!")
    print(f"Quote         : {quote}")

    garis()
    print("Status        : Program berhasil dijalankan.")
    garis()

    with open("hasil_project_pekan_9.txt", "w", encoding="utf-8") as file:
        file.write("PROJECT PEKAN 9 - CREATIVE HELLO WORLD\n")
        file.write("=" * 50 + "\n")
        file.write(f"Nama Pengguna : {nama}\n")
        file.write(f"Waktu Akses   : {waktu}\n")
        file.write("Output        : Hello World dari Google Colab menuju GitHub!\n")
        file.write(f"Quote         : {quote}\n")
        file.write("Status        : Program berhasil dijalankan.\n")

    print("File hasil_project_pekan_9.txt berhasil dibuat.")

if __name__ == "__main__":
    main()
