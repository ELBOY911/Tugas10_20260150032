# ===================== STRUKTUR DATA =====================
# Tuple: data statis kategori barang
KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")

# List of Dictionaries: database barang
daftar_barang = []

# Set: menyimpan semua id_barang yang unik
set_id_terdaftar = set()


# ===================== FUNGSI BANTU =====================
def input_angka(pesan):
    """Meminta input angka (int) >= 0. Ulangi terus jika bukan angka."""
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < 0:
                print("  [!] Angka tidak boleh negatif. Silakan coba lagi.")
                continue
            return nilai
        except ValueError:
            print("  [!] Input harus berupa angka! Silakan masukkan ulang.")


def pilih_kategori():
    """Menampilkan kategori dari tuple dan meminta pengguna memilih."""
    print("Pilih Kategori:")
    for nomor, kategori in enumerate(KATEGORI_BARANG, start=1):
        print(f"  {nomor}. {kategori}")

    while True:
        try:
            pilihan = int(input("Masukkan nomor kategori: "))
            if 1 <= pilihan <= len(KATEGORI_BARANG):
                return KATEGORI_BARANG[pilihan - 1]
            print(f"  [!] Pilihan harus antara 1 sampai {len(KATEGORI_BARANG)}.")
        except ValueError:
            print("  [!] Input harus berupa angka! Silakan masukkan ulang.")


def cari_barang(id_barang):
    """Mencari barang di List berdasarkan ID. Mengembalikan dict atau None."""
    for barang in daftar_barang:
        if barang["id_barang"] == id_barang:
            return barang
    return None


# ===================== FITUR 1: TAMBAH BARANG =====================
def tambah_barang():
    print("\n=== TAMBAH BARANG ===")

    id_barang = input("ID Barang (contoh: ELK-01): ").strip().upper()
    if id_barang == "":
        print("[X] ID Barang tidak boleh kosong.")
        return

    # Validasi menggunakan Set
    if id_barang in set_id_terdaftar:
        print(f"[X] ERROR: ID '{id_barang}' sudah terdaftar! Input ditolak.")
        return

    nama = input("Nama Barang: ").strip()
    if nama == "":
        print("[X] Nama Barang tidak boleh kosong.")
        return

    # Validasi harga & stok menggunakan try-except ValueError
    harga = input_angka("Harga (angka): ")
    stok = input_angka("Stok (angka): ")
    kategori = pilih_kategori()

    barang_baru = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori,
    }

    daftar_barang.append(barang_baru)
    set_id_terdaftar.add(id_barang)
    print(f"[V] Barang '{nama}' berhasil ditambahkan!")


# ===================== FITUR 2: LIHAT SEMUA BARANG =====================
def lihat_barang():
    print("\n=== DAFTAR BARANG ===")

    if len(daftar_barang) == 0:
        print("Belum ada barang di inventaris.")
        return

    garis = "-" * 86
    print(garis)
    print(f"{'No':<4}{'ID':<10}{'Nama':<22}{'Harga':>16}{'Stok':>6}  {'Kategori':<12}Keterangan")
    print(garis)

    for nomor, barang in enumerate(daftar_barang, start=1):
        keterangan = "Stok Menipis" if barang["stok"] < 3 else ""
        harga_format = f"Rp {barang['harga']:,}".replace(",", ".")
        print(
            f"{nomor:<4}{barang['id_barang']:<10}{barang['nama']:<22}"
            f"{harga_format:>16}{barang['stok']:>6}  {barang['kategori']:<12}{keterangan}"
        )

    print(garis)
    print(f"Total jenis barang: {len(daftar_barang)}")


# ===================== FITUR 3: HAPUS BARANG =====================
def hapus_barang():
    print("\n=== HAPUS BARANG ===")

    id_barang = input("Masukkan ID Barang yang ingin dihapus: ").strip().upper()
    barang = cari_barang(id_barang)

    if barang is None:
        print("[X] Barang tidak ditemukan.")
        return

    daftar_barang.remove(barang)        # hapus dari List
    set_id_terdaftar.discard(id_barang)  # hapus dari Set
    print(f"[V] Barang '{barang['nama']}' (ID: {id_barang}) berhasil dihapus!")


# ===================== MENU UTAMA =====================
def tampilkan_menu():
    print("\n" + "=" * 38)
    print("   INVENTARIS TOKO ELEKTRONIK MAJU JAYA")
    print("=" * 38)
    print("1. Tambah Barang")
    print("2. Lihat Semua Barang")
    print("3. Hapus Barang")
    print("4. Keluar")
    print("-" * 38)


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_barang()
        elif pilihan == "3":
            hapus_barang()
        elif pilihan == "4":
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            break
        else:
            print("[!] Pilihan tidak valid. Masukkan angka 1-4.")


if __name__ == "__main__":
    main()