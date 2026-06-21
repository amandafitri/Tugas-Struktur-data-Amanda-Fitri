# 📦 Sistem Inventori Manajemen Gudang dan Barang

Aplikasi ini adalah sistem manajemen inventori berbasis teks (*Command_line Interface*) yang dirancang khusus untuk mengelola operasional pencatatan barang di dalam gudang secara efisien. Aplikasi ini dibangun menggunakan bahasa pemrograman **Pyhton** dengan menerapkan konsep Struktur Data dinamis demi memenuhi standar penilaian proyek Akhir (UAS).

---

## 🛠️ Implementasi Struktur Data

Aplikasi ini menggunakan kombinasi dua jenis struktur data utama untuk memastikan pemrosesan data berjalan ptimal:

1. **Linked List (Data Barang):**
   * Digunakan sebagai basis penyimpanan utama data barang di memori selama program berjalan.
   * Setiap barang direpresentasikan sebagai sebuah 'Node' yang menyimpan informasi ID, Nama, dan Harga, serta memiliki penunjuk (*pointer*) ke barang berikutnya.
   * Mengizinkan alokasi memori yang dinamis sehingga penambahan dan penghapusan barang di gudang tidak dibatasi oleh ukuran array statis.

---

2. **Queue / Antrean (Riwayat Sesi):**
   * Digunakan untuk mencatat setiap aktivitas log transaksi (seperti menanbah barang atau memperbarui stok) secara kronologis berdasarkan urutan waktu kejadian.
   * Menerapkan prinsip *First-In, First-Out* (FIFO), di mana riwayat aktivitas yang pertama kali dilakukan akan muncul di urutan pertama saat log ditampilkan.

---

## 💾 Sistem Database (Flat File .CSV)

Aplikasi ini mengimplementasikan konsep *data persistence* dengan menggunakan file **'inventori.csv'** sebagai database lokal.
* **Saat Program Dimulai;** Sistem otomatis membaca seluruh baris data dari file CSV dan memasukkan ke dalam struktur data Linked List di memori.
* **Saat Program Selesai (menu 7):** Sistem otomatis melakukan ekspor ulang dari Linked List ke dalam file CSV agar semua perubahan data tersimpan secara permanen dan tidak hilang ketika laptop dimatikan.

---

## 🚀 Fitur Aplikasi (Operasi CRUD & Tambahan)

Sistem ini mendukung penuh operasi manipulasi data logitik secara lengkap:

* **[C]reate - Tambah Barang Baru:** Memasukkan objek barang baru ke dalam gudang dengan validasi ID unik (ID ganda akan otomatis ditolak oleh sistem).
* **[R]ead - Tampilkan Semua Barang:** Menyajikan tabel seluruh data barang beserta rincian jumlah stok dan harga satuannya saat ini.
* **[U]pdate - Perbarui Data Barang:** Memperbarui nilai jumlah stok atau harga barang yang sudah terdaftar berdasarkan pencarian kodenya.
* **[D]elete - Hapus Barang:** Mengeluarkan data barang dari daftar Linked List apabila barang tersebut sudah habis atau tidak didistribusikan lagi.
* **Sorting (Pengurutan):** Mengurutkan tampilan daftar inventoriberdasarkan **Jumlah Stok Terkecil** untuk mempermudah manajemen *restocking* barang yang menipis.
* **Riwayat Aktivitas (Queue Log):** Menampilkan daftar log kronologis aktivitas yang dilakukan oleh pengguna selama sesi aplikasi aktif berjalan.

---

## 💻 Cara Menjalankan Aplikasi

1. Pastikan folder kerja anda aktif di Terminal. jika belum, masuk ke direktori file menggunakan perintah:
'''bash
cd main.py