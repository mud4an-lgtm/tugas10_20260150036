from databasee import KATEGORI_BARANG,daftar_barang,set_id_terdaftar

def tambah_barang():
    print("\n===== TAMBAH BARANG =====")

    id_barang = input("Masukkan ID Barang: ").strip()

    if id_barang in set_id_terdaftar:
        print("ID barang sudah terdaftar!")
        return

    nama = input("Masukkan Nama Barang: ")

    while True:
        try:
            harga = int(input("Masukkan Harga: "))
            stok = int(input("Masukkan Stok: "))
            break
        except ValueError:
            print("Harga dan stok harus berupa angka!")

    print("\nPilih Kategori:")
    for i, kategori in enumerate(KATEGORI_BARANG, start=1):
        print(f"{i}. {kategori}")

    while True:
        try:
            pilihan = int(input("Pilih kategori (1-4): "))
            if 1 <= pilihan <= len(KATEGORI_BARANG):
                kategori = KATEGORI_BARANG[pilihan - 1]
                break
            print("Kategori tidak tersedia!")
        except ValueError:
            print("Masukkan angka!")

    barang = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori
    }

    daftar_barang.append(barang)
    set_id_terdaftar.add(id_barang)

    print("Barang berhasil ditambahkan!")


# FITUR 2: LIHAT BARANG
def lihat_barang():
    print("\n===== DAFTAR BARANG =====")

    if len(daftar_barang) == 0:
        print("Belum ada barang!")
        return

    print("-" * 90)
    print(f"{'ID':<12} {'Nama':<18} {'Harga':<15} {'Stok':<8} {'Kategori':<15} {'Status'}")
    print("-" * 90)

    for barang in daftar_barang:
        if barang["stok"] < 3:
            status = "Stok Menipis"
        else:
            status = "Tersedia"

        print(
            f"{barang['id_barang']:<12} "
            f"{barang['nama']:<18} "
            f"{barang['harga']:<15,} "
            f"{barang['stok']:<8} "
            f"{barang['kategori']:<15} "
            f"{status}"
        )

    print("-" * 90)


# FITUR 3: HAPUS BARANG
def hapus_barang():
    print("\n===== HAPUS BARANG =====")

    id_barang = input("Masukkan ID barang: ").strip()

    barang_ditemukan = None

    for barang in daftar_barang:
        if barang["id_barang"] == id_barang:
            barang_ditemukan = barang
            break

    if barang_ditemukan is None:
        print("Barang tidak ditemukan")
    else:
        daftar_barang.remove(barang_ditemukan)
        set_id_terdaftar.discard(id_barang)
        print("Barang berhasil dihapus!")
