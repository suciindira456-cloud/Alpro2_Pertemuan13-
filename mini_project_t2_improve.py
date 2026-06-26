import os

print("=" * 40)
print("Nama : Indira Suci Fitriani")
print("NIM  : 552010125006")
print("=== MINI PROJECT NILAI MAHASISWA ===")
print("=" * 40)


# Membersihkan terminal
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# Membaca data dari file
def baca_file(nama_file):
    data = {}

    try:
        with open(nama_file, "r") as file:
            for baris in file:
                nim, nilai = baris.strip().split(",")
                data[nim] = float(nilai)

    except FileNotFoundError:
        print("File belum tersedia. Data baru akan dibuat.")

    return data


# Menyimpan data ke file
def simpan_file(nama_file, data):
    try:
        with open(nama_file, "w") as file:
            for nim, nilai in data.items():
                file.write(f"{nim},{nilai}\n")

        print("Data berhasil disimpan.")

    except Exception:
        print("Terjadi kesalahan saat menyimpan data.")


# Sorting menggunakan Discussion (Exchange) Sort
def sorting_nilai(data):
    items = list(data.items())

    for i in range(len(items) - 1):
        for j in range(i + 1, len(items)):
            if items[i][1] > items[j][1]:
                items[i], items[j] = items[j], items[i]

    return items


# Mencari data
def cari_data(data):
    nim = input("Masukkan NIM yang dicari (contoh: 552010125006): ")

    if nim in data:
        print("\nData ditemukan")
        print("NIM   :", nim)
        print("Nilai :", data[nim])
    else:
        print("Data tidak ditemukan.")


# Menambah data
def tambah_data(data):

    nim = input("Masukkan NIM (hanya angka): ")

    if not nim.isdigit():
        print("NIM harus berupa angka.")
        return

    if nim in data:
        print("NIM sudah ada.")
        return

    try:
        nilai = float(input("Masukkan Nilai (0 - 100): "))

        if nilai < 0 or nilai > 100:
            print("Nilai harus antara 0 sampai 100.")
            return

        data[nim] = nilai
        print("Data berhasil ditambahkan.")

    except ValueError:
        print("Nilai harus berupa angka.")


# Menampilkan data
def tampilkan_data(data):

    if len(data) == 0:
        print("Belum ada data.")
        return

    print("=" * 30)
    print("NIM\t\tNilai")
    print("=" * 30)

    for nim, nilai in data.items():
        print(f"{nim}\t{nilai}")


# Menu
def tampilkan_menu():
    print("=== MINI PROJECT NILAI MAHASISWA ===")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Sorting Nilai")
    print("4. Cari Data")
    print("5. Simpan Data")
    print("6. Keluar")


# Program utama
def main():

    nama_file = "data.txt"
    data = baca_file(nama_file)

    while True:

        clear_screen()
        tampilkan_menu()

        pilih = input("\nPilih menu (isi angka 1-6): ")

        clear_screen()

        if pilih == "1":
            tambah_data(data)

        elif pilih == "2":
            tampilkan_data(data)

        elif pilih == "3":

            hasil = sorting_nilai(data)

            if len(hasil) == 0:
                print("Belum ada data.")
            else:
                print("Data Setelah Sorting Nilai")
                print("=" * 30)
                print("NIM\t\tNilai")
                print("=" * 30)

                for nim, nilai in hasil:
                    print(f"{nim}\t{nilai}")

        elif pilih == "4":
            cari_data(data)

        elif pilih == "5":
            simpan_file(nama_file, data)

        elif pilih == "6":
            print("Terima kasih telah menggunakan program.")
            break

        else:
            print("Menu hanya boleh diisi angka 1 sampai 6.")

        input("\nTekan Enter untuk kembali ke menu...")


main()