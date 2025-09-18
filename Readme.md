### Management Perpustakaan 
##### Proyek ini mengimplementasikan sistem manajemen perpustakaan sederhana berbasis konsol menggunakan bahasa pemrograman Python. Arsitektur program disusun dengan pendekatan pemrograman berorientasi objek (object-oriented programming - OOP), yang secara fundamental mengorganisasi kode ke dalam kelas untuk merepresentasikan entitas-entitas dalam domain permasalahan. Tiga kelas utama yang didefinisikan adalah Buku, Anggota, dan Perpustakaan, yang masing-masing mengelola data dan perilaku (metode) terkait. Pendekatan ini memfasilitasi modularitas, enkapsulasi data, dan reusabilitas kode, menjadikan struktur program lebih terorganisir dan mudah dipelihara. Selain itu, proyek ini memanfaatkan pustaka eksternal prettytable untuk menampilkan data secara terstruktur dalam format tabel, serta getpass untuk input kata sandi yang aman.

### Struktur dan Fungsionalitas Kode
##### Kode inti dari proyek ini berpusat pada interaksi antara tiga kelas utama. Kelas Buku berfungsi sebagai cetak biru (blueprint) untuk objek buku, menyimpan atribut seperti judul, penulis, tahun terbit, dan stok. Kelas Anggota merepresentasikan pengguna sistem, dengan atribut seperti nama, ID, dan daftar buku yang sedang dipinjam; kelas ini juga memiliki metode untuk meminjam dan mengembalikan buku. Selanjutnya, kelas Perpustakaan berperan sebagai controller utama yang mengelola koleksi buku dan anggota. Di dalamnya, terdapat metode untuk menambah buku dan anggota, mencari entitas berdasarkan kriteria tertentu, dan menampilkan daftar lengkap buku serta anggota. Data awal untuk buku dan anggota disimpan dalam bentuk list of tuples, yang kemudian diinisialisasi menjadi objek-objek kelas terkait.

### Prosedur Pengoperasian
##### Untuk menjalankan program ini, pastikan Anda telah menginstal dependensi yang diperlukan. Pustaka prettytable dapat diinstal menggunakan  
``` 

pip install prettytable 

```
##### Setelah dependensi terpenuhi, program dapat dieksekusi langsung melalui terminal Python. Antarmuka berbasis teks akan muncul, menyediakan menu utama dengan opsi untuk login, registrasi, atau keluar. Pengguna dapat mendaftar sebagai anggota baru dengan nama, ID, dan kata sandi, atau masuk menggunakan kredensial yang telah disediakan. Setelah login, menu utama akan berubah, memungkinkan pengguna untuk meminjam atau mengembalikan buku, serta melihat daftar buku dan anggota yang tersedia. Jika ID anggota yang digunakan adalah admin (1415), pengguna juga memiliki otoritas untuk menambahkan buku baru ke dalam koleksi perpustakaan.
