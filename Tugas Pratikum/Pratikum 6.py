# Program Daftar Nilai Mahasiswa
# Menggunakan Fungsi: tambah(), tampilkan(), hapus(), ubah()

data = {}  # dictionary untuk menyimpan data mahasiswa

def tambah():
    print("=== Tambah Data Mahasiswa ===")
    nama = input("Masukkan Nama Mahasiswa : ")
    nilai = float(input("Masukkan Nilai : "))
    data[nama] = nilai
    print("Data berhasil ditambahkan.\n")

def tampilkan():
    print("=== Daftar Nilai Mahasiswa ===")
    if not data:
        print("Belum ada data.\n")
    else:
        for nama, nilai in data.items():
            print(f"Nama : {nama} \t Nilai : {nilai}")
        print()

def hapus(nama):
    if nama in data:
        del data[nama]
        print(f"Data mahasiswa '{nama}' berhasil dihapus.\n")
    else:
        print(f"Data dengan nama '{nama}' tidak ditemukan.\n")

def ubah(nama):
    if nama in data:
        nilai_baru = float(input("Masukkan nilai baru : "))
        data[nama] = nilai_baru
        print(f"Data mahasiswa '{nama}' berhasil diubah.\n")
    else:
        print(f"Data dengan nama '{nama}' tidak ditemukan.\n")

# Menu Utama
while True:
    print("=== MENU ===")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Ubah Data")
    print("4. Hapus Data")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        tambah()
    elif pilihan == "2":
        tampilkan()
    elif pilihan == "3":
        nama = input("Masukkan nama yang akan diubah: ")
        ubah(nama)
    elif pilihan == "4":
        nama = input("Masukkan nama yang akan dihapus: ")
        hapus(nama)
    elif pilihan == "5":
        print("Program selesai. Terima kasih.")
        break
    else:
        print("Pilihan tidak valid. Coba lagi.\n")
