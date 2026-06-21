import csv
import os

class NodeBarang:
    def __init__(self, id_barang, nama, stok, harga):
        self.id_barang = id_barang
        self.nama = nama
        self.stok = int(stok)
        self.harga = int(harga)
        self.next = None 

class LinkedListInventori:
    def __init__(self):
        self.head = None 

    def tambah_barang(self, id_barang, nama, stok, harga):
        baru = NodeBarang(id_barang, nama, stok, harga)
        if not self.head:
            self.head = baru
            return
        temp = self.head
        while temp.next:
            if temp.id_barang == id_barang:
                print(f"⚠️ ID {id_barang} sudah ada!")
                return 
            temp = temp.next
        if temp.id_barang == id_barang:
            print(f"⚠️ ID {id_barang} sudah ada!")
            return
        temp.next = baru

def tampilkan_barang(self):
    if not self.head:
        print("📦 Inventori kosong.")
        return []

    barang_list = []
    temp = self.head
    print("\n=== DAFTAR INVENTORI BARANG ===")
    print(f"{'ID':<10} | {'Nama Barang':<20} | {'Stok':<10} | {'Harga':<10}")
    print("-" * 60)
    while temp:
        print(f"{temp.id_barang:<10} | {temp.nama:<20} |{temp.stok:<10} | Rp{temp.harga:<10}")
        barang_list.append(temp)
        temp = temp.next
    return barang_list

def update_barang(self, id_barang, nama_baru, stok_baru, harga_baru):
    temp = self.head
    while temp:
        if temp.id_barang == id_barang:
            temp.nama = nama_baru
            temp.stok = int(stok_baru)
            temp.harga = int(harga_baru)
            return True
        temp = temp.next
    return False

def hapus_barang(self, id_barang):
    temp = self.head

    if temp and temp.id_barang == id_barang:
        self.head = temp.next
        return True

    prev = None 
    while temp and temp.id_barang != id_barang:
        prev = temp
        prev = temp.next

    if not temp:
        return False

    prev.next = temp.next
    return True

class AntreanTransaksi:
    def __init__(self):
        self.queue = []

    def tambah_log(self, aktivitas):
        self.queue.append(aktivitas)

    def tampilkan_log(self):
        if not self.queue:
            print("🕒 Belum ada riwayat aktivitas sesi ini.")
            return
        print("\n=== RIWAYAT AKTIVITAS SESI INI (QUEUE) ===")
        for i, log in enumerate(self.queue, 1):
            print(f"{i}. {log}")

CSV_FILE = 'inventori.csv'

def simpan_ke_csv(ll_inventori):
    with open(CSV_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['id_barang', 'nama', 'stok', 'harga'])
        temp = ll_inventori.head
        while temp:
            writer.writerow([temp.id_barang, temp.nama, temp.stok, temp.harga])
            temp = temp.next

def muat_dari_csv(ll_inventori):
    if not os.path.exists(CSV_FILE):
        return
    with open(CSV_FILE, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            ll_inventori.tambah_barang(row['id_barang'], row['nama'], row['stok'], row['harga'])

def urutkan_stok_terkecil(ll_inventori):
    barang.list = []
    temp = ll_inventori.head
    while temp:
        barang_list.append(temp)
        temp = temp.next

    if not barang_list:
        print("📦 Inventori kosong, tidak ada yang bisa diurutkan. ")
        return

    n = len(barang_list)
    for i in range(n):
        for j in range(0, n-i-1):
            if barang_list[j].stok > barang_list[j+1].stok:

               barang_list[j], barang_list[j+1] = barang_list[j+1], barang_list[j]

    print("\n=== BARANG DIURUTKAN BERDASARKAN STOK TERKECIL (SORTING) ===")
    print(f"{'ID':<10} | {'Nama Barang':<20} | {'Stok':<10} | {'Harga':<10}")
    print("-" * 60)
    for b in barang_list:
        print(f"{b.id_barang:<10} | {b.nama:<20} | {b.stok:<10} | {b.harga:<10}")

def main():
    inventori = LinkedListInventori()
    riwayat = AntreanTransaksi()
    muat_dari_csv(inventori)

    while True:
        print("\n========= MENU SISTEM INVENTORI =========")
        print("1. Tampilkan Semua Barang (Read)")
        print("2. Tambah Barang Baru (Create)")
        print("3. Update Data Barang (Update)")
        print("4. Hapus Barang (Delete)")
        print("5. Urutkan Barang Berdasarkan Stok Terkecil (Sorting)")
        print("6. Lihat Riwayat Sesi Ini (Queue)")
        print("7. Keluar & Simpan")
        pilihan = input("Pilih menu (1-7): ")

        if pilihan == '1':
            inventori.tampilkan_barang()

        elif pilihan == '2':
            print("\n--- Tambah Barang ---")
            id_b = input("Masukkan ID Barang: ")
            nama = input("Masukkan Nama Barang: ")
            stok = input("Masukkan Jumlah Stok: ")
            harga = input("Masukkan Harga Satuan: ")
            inventori.tambah_barang(id_b, nama, stok, harga)
            riwayat.tambah_log(f"Menambajkan barang baru: {nama} (ID: {id_b})")
            print("✅ Barang berhasil ditambahkan!")

        elif pilihan == '3':
            print("\n--- Update Data Barang ---")
            id_b = input("Masukkan ID Barang yang akan diupdate: ")
            nama = input("Masukkan Nama Baru: ")
            stok = input("Masukkan Jumlah Stok Baru: ")
            harga = input ("Masukkan Harga Baru: ")
            if inventori.update_barang(id_b, nama, sstok, harga):
                riwayat,tambah_log(f"Mengupdate data barang ID: {id_b}")
                print("✅ Data barang berhasil diperbarui!")
            else:
                print("❌ ID Barang tidak ditemukan.")

        elif pilihan == '4':
            print("\n--- Hapus Barang ---")
            id_b = input("Masukkan ID Barang yang akan dihapus: ")
            if inventori.hapus_barang(id_b):
                riwayat.tambah_log(f"Menghapus Barang ID: {id_b}")
                print("✅ Barang berhasil dihapus!")
            else:
                print("❌ ID Barang tidak ditemukan. ")

        elif pilihan == '5':
            urutkan_stok_terkecil(inventori)

        elif pilihan == '6':
            riwayat.tampilkan_log()

        elif pilihan == '7':
            simpan_ke_csv(inventori)
            print("\n💾 Data berhasil disimpan ke 'inventori.csv'. program selesai. Semangat UAS-nya!")
            Break 
        else:
            print("⚠️ Pilihan tidak valid, silahkan coba lagi.")

if __name__ == '__main__':
    main()
