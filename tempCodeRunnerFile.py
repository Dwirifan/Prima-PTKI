import json
from utils import (
    tambah_barang_baru,
    tampilkan_semua_barang,
    tambah_ke_daftar_belanja,
    tampilkan_daftar_belanja,
    tampilkan_riwayat_penjualan,
    simpan_data,
    muat_data
)

# Muat data dari file JSON
data = muat_data()

while True:
    print("\n=== SISTEM MANAJEMEN TOKO (PRO) ===")
    print("1. Tambah Barang Baru ke Toko")
    print("2. Lihat Barang di Toko")
    print("3. Tambah ke Daftar Belanja")
    print("4. Lihat Daftar Belanja")
    print("5. Lihat Riwayat Penjualan")
    print("6. Simpan & Keluar")

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        tambah_barang_baru(data["toko"])
    elif pilihan == "2":
        tampilkan_semua_barang(data["toko"])
    elif pilihan == "3":
        tambah_ke_daftar_belanja(data)
    elif pilihan == "4":
        tampilkan_daftar_belanja(data["belanja"])
    elif pilihan == "5":
        tampilkan_riwayat_penjualan(data["penjualan"])
    elif pilihan == "6":
        simpan_data(data)
        print(" Data berhasil disimpan. Terima kasih!")
        break
    else:
        print(" Pilihan tidak valid. Coba lagi.")
