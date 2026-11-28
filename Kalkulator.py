
def penjumlahan(a, b):
    return a + b


def pengurangan(a, b):
    return a - b


def main():
    print("===== KALKULATOR SEDERHANA =====")
    print("1. Penjumlahan")
    print("2. Pengurangan")

    pilihan = input("Pilih operasi (1/2): ")

    if pilihan not in ["1", "2"]:
        print("Pilihan tidak valid.")
        return

    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))

    if pilihan == "1":
        hasil = penjumlahan(angka1, angka2)
    else:
        hasil = pengurangan(angka1, angka2)

    print("Hasil:", hasil)


if __name__ == "__main__":
    main()
