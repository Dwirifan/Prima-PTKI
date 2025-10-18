import json
import os
from datetime import datetime

DATA_FILE = "data.json"

# === File Handling ===
def muat_data():
    """Memuat data dari file JSON, jika tidak ada akan buat baru."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    else:
        data_baru = {"toko": [], "belanja": [], "penjualan": []}
        simpan_data(data_baru)
        return data_baru

def simpan_data(data):
    """Menyimpan data ke file JSON."""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# === Manajemen Barang ===
def tambah_barang_baru(toko):
    """Menambah barang baru ke dalam toko."""
    try:
        nama = input("Masukkan nama barang: ").strip().lower()
        tipe = input("Masukkan tipe barang (misal: makanan, minuman, kebutuhan rumah): ").strip().capitalize()
        harga = int(input("Masukkan harga barang: "))
        stok = int(input("Masukkan stok barang: "))

        for b in toko:
            if b["nama"] == nama:
                print("Barang sudah ada di toko.")
                return

        toko.append({"nama": nama, "tipe": tipe, "harga": harga, "stok": stok})
        print(f"Barang '{nama}' berhasil ditambahkan (stok {stok}, harga Rp{harga}).")

    except ValueError:
        print("Harga dan stok harus berupa angka!")

def tampilkan_semua_barang(toko):
    """Menampilkan semua barang di toko."""
    if not toko:
        print("Belum ada barang di toko.")
    else:
        print("\n=== DAFTAR BARANG DI TOKO ===")
        for i, barang in enumerate(toko, start=1):
            print(f"{i}. {barang['nama'].capitalize()} - {barang['tipe']} - Rp{barang['harga']} | Stok: {barang['stok']}")

# === Daftar Belanja ===
def tambah_ke_daftar_belanja(data):
    """Menambah barang ke daftar belanja dan mengurangi stok."""
    toko = data["toko"]
    belanja = data["belanja"]
    penjualan = data["penjualan"]

    if not toko:
        print("Belum ada barang di toko. Tambahkan dulu!")
        return

    tampilkan_semua_barang(toko)
    nama = input("Masukkan nama barang yang ingin dibeli: ").lower()

    barang_ditemukan = next((b for b in toko if b["nama"] == nama), None)
    if barang_ditemukan is None:
        print("Barang tidak ditemukan.")
        return

    try:
        jumlah = int(input("Masukkan jumlah yang ingin dibeli: "))

        if jumlah > barang_ditemukan["stok"]:
            print(f"Stok tidak cukup. Stok tersisa: {barang_ditemukan['stok']}")
            return

        total = barang_ditemukan["harga"] * jumlah
        barang_ditemukan["stok"] -= jumlah

        belanja.append({
            "nama": barang_ditemukan["nama"],
            "tipe": barang_ditemukan["tipe"],
            "jumlah": jumlah,
            "total": total
        })

        penjualan.append({
            "nama": barang_ditemukan["nama"],
            "jumlah": jumlah,
            "total": total,
            "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        print(f"{jumlah} {nama} berhasil dibeli (Rp{total}). Stok tersisa: {barang_ditemukan['stok']}")

    except ValueError:
        print("Jumlah harus berupa angka!")

def tampilkan_daftar_belanja(belanja):
    """Menampilkan daftar belanja."""
    if not belanja:
        print("Daftar belanja masih kosong.")
    else:
        print("\n=== DAFTAR BELANJA ANDA ===")
        total_semua = 0
        for item in belanja:
            print(f"- {item['nama'].capitalize()} ({item['tipe']}) x {item['jumlah']} = Rp{item['total']}")
            total_semua += item["total"]
        print(f"\nTotal yang harus dibayar: Rp{total_semua}")

# === Riwayat Penjualan ===
def tampilkan_riwayat_penjualan(penjualan):
    """Menampilkan semua riwayat penjualan."""
    if not penjualan:
        print("Belum ada transaksi penjualan.")
    else:
        print("\n=== RIWAYAT PENJUALAN ===")
        total_pendapatan = 0
        for i, item in enumerate(penjualan, start=1):
            print(f"{i}. {item['nama'].capitalize()} x {item['jumlah']} = Rp{item['total']} ({item['tanggal']})")
            total_pendapatan += item["total"]
        print(f"\nTotal Pendapatan: Rp{total_pendapatan}")
