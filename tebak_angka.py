import random

def game_tebak_angka():
    """
    Fungsi untuk menjalankan game tebak angka.
    """
    print("Selamat datang di Game Tebak Angka!")
    print("Saya memikirkan sebuah angka antara 1 dan 100.")
    print("Coba tebak angka itu!")

    angka_rahasia = random.randint(1, 100)
    jumlah_tebakan = 0

    while True:
        try:
            tebakan_pemain = int(input("Masukkan tebakan Anda: "))
            jumlah_tebakan += 1

            if tebakan_pemain < angka_rahasia:
                print("Angka terlalu kecil! Coba lagi.")
            elif tebakan_pemain > angka_rahasia:
                print("Angka terlalu besar! Coba lagi.")
            else:
                print(f"Selamat! Anda berhasil menebak angka {angka_rahasia}!")
                print(f"Anda membutuhkan {jumlah_tebakan} tebakan.")
                break
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

game_tebak_angka()