print ("=", 20)
print (" Nama : Indira Suci Fitriani")
print (" NIM : 552010125006")
print ("=== MINI PROJECT NILAI MAHASISWA ===")
print ("=", 20)

def baca_file(nama_file):
    data = {}
    try:
        with open(nama_file, "r") as file:
            for baris in file:
                nim, nilai = baris.strip().split(",")
                data[nim] = float(nilai)
    except FileNotFoundError:
        print("File belum tersedia, membuat data baru.")
    return data

def simpan_file(nama_file, data):
    with open(nama_file, "w") as file:
        for nim, nilai in data.items():
            file.write(f"{nim},{nilai}\n")

def sorting_nilai(data):
    items = list(data.items())

    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0 and items[j][1] > key[1]:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = key

    return items

def cari_data(data):
    nim = input("Masukkan NIM yang dicari: ")
    if nim in data:
        print("Nilai:", data[nim])
    else:
        print("Data tidak ditemukan.")

def tampilkan_menu():
    print("\n=== MINI PROJECT NILAI MAHASISWA ===")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Sorting Nilai")
    print("4. Cari Data")
    print("5. Simpan & Keluar")

def tambah_data(data):
    nim = input("Masukkan NIM: ")
    try:
        nilai = float(input("Masukkan nilai: "))
        data[nim] = nilai
    except ValueError:
        print("Nilai harus angka.")

def tampilkan_data(data):
    for nim, nilai in data.items():
        print(f"{nim} : {nilai}")

def main():
    nama_file = "data.txt"
    data = baca_file(nama_file)

    while True:
        tampilkan_menu()
        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_data(data)
        elif pilih == "2":
            tampilkan_data(data)
        elif pilih == "3":
            hasil = sorting_nilai(data)
            print("Data terurut:")
            for nim, nilai in hasil:
                print(nim, nilai)
        elif pilih == "4":
                cari_data(data)
        elif pilih == "5":
            simpan_file(nama_file, data)
            print("Data disimpan. Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")

main()