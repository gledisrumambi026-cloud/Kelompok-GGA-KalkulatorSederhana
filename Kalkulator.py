def penjumlahan(a, b):
    return a + b


def pengurangan(a, b):
    return a - b


def perkalian(a, b):
    return a * b


def pembagian(a, b):
    if b == 0:
        return "Error: Tidak bisa membagi dengan nol."
    return a / b


def main():
    print("===== KALKULATOR SEDERHANA =====")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")

    pilihan = input("Pilih operasi (1/2/3/4): ")

    if pilihan not in ["1", "2", "3", "4"]:
        print("Pilihan tidak valid.")
        return

    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))

    if pilihan == "1":
        hasil = penjumlahan(angka1, angka2)
    elif pilihan == "2":
        hasil = pengurangan(angka1, angka2)
    elif pilihan == "3":
        hasil = perkalian(angka1, angka2)
    else:
        hasil = pembagian(angka1, angka2)

    print("Hasil:", hasil)


if __name__ == "__main__":
    main()
