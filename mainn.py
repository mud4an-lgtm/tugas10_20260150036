from fiturr import tambah_barang,lihat_barang,hapus_barang
def menu_utama():
    while True:
        print("\n===== TOKO ELEKTRONIK MAJU JAYA =====")
        print("1. Tambah Barang")
        print("2. Lihat Semua Barang")
        print("3. Hapus Barang")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_barang()
        elif pilihan == "3":
            hapus_barang()
        elif pilihan == "4":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")


# MENJALANKAN PROGRAM
menu_utama()
