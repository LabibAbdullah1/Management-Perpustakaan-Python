import getpass
from prettytable import PrettyTable

class Buku: #class buku dan format penampilannya
    def __init__(self, judul, penulis, tahun_terbit, stok):
        self.judul = judul
        self.penulis = penulis
        self.tahun_terbit = tahun_terbit
        self.stok = stok

    def __str__(self):
        return f"{self.judul} oleh {self.penulis} ({self.tahun_terbit}) - Stok: {self.stok}"

class Anggota: #class anggota perpustakaan
    def __init__(self, nama, id_anggota, password):
        self.nama = nama
        self.id_anggota = id_anggota
        self.password = password
        self.buku_dipinjam = []

    def pinjam_buku(self, buku):# fungsi peminjaman buku
        if buku.stok > 0:
            self.buku_dipinjam.append(buku)
            buku.stok -= 1
            print(f"Buku {buku.judul} berhasil dipinjam oleh {self.nama}.")
        else:
            print(f"Maaf, buku {buku.judul} sedang habis.")

    def kembalikan_buku(self, buku): #fungsi pengembalian buku
        if buku in self.buku_dipinjam:
            self.buku_dipinjam.remove(buku)
            buku.stok += 1
            print(f"terimakasih, buku {buku.judul} berhasil dikembalikan oleh {self.nama}.")
        else:
            print(f"{self.nama} tidak meminjam {buku.judul}.")

    def __str__(self):#fungsi srting untuk menampilkan data anggota
        return f"---{self.nama} "

class Perpustakaan:# class perpustakaan
    def __init__(self):
        # Daftar buku dalam bentuk list of tuples
        self.data_buku = [
    ("Bumi Manusia", "Pramoedya Ananta Toer", 1980, 5),
    ("Laskar Pelangi", "Andrea Hirata", 2005, 7),
    ("Cantik Itu Luka", "Eka Kurniawan", 2002, 3),
    ("Perahu Kertas", "Dee Lestari", 2012, 6),
    ("Anak Semua Bangsa", "Pramoedya Ananta Toer", 1979, 4),
    ("Filosofi Teras", "Henry Manampiring", 2018, 8),
    ("Gadis Kretek", "Ratih Kumala", 2018, 2),
    ("Laut Bercerita", "Leila S. Chudori", 2015, 5),
    ("Pulang", "Leila S. Chudori", 2016, 6),
    ("Hujan Bulan Juni", "Sapardi Djoko Damono", 2004, 4),
    ("Sang Pemimpi", "Andrea Hirata", 2006, 7),
    ("Ayat-Ayat Cinta", "Habiburrahman El Shirazy", 2004, 3),
    ("Cinta di Ujung Jalan", "Tere Liye", 2010, 5),
    ("Rindu", "Tere Liye", 2011, 6),
    ("Negeri 5 Menara", "A. Fuadi", 2009, 4),
    ("Bintang di Surga", "A. Fuadi", 2004, 3),
    ("Cinta dan Logika", "Tere Liye", 2012, 5),
    ("Kisah 1001 Malam", "Berbagai Penulis", 2000, 2),
    ("Siti Nurbaya", "Marah Rusli", 1922, 1),
    ("Hujan di Ujung Kota", "Tere Liye", 2013, 6),
    ("Cinta dalam Sepotong Roti", "Tere Liye", 2014, 5),
    ("Keluarga Cemara", "Arswendo Atmowiloto", 1994, 7),
    ("Buku Harian Nayla", "Diana Rikasari", 2013, 4),
    ("Buku Pintar Cinta", "Tere Liye", 2015, 3),
    ("Kisah Tanah Jawa", "Seno Gumira Ajidarma", 1995, 2),
    ("Sampai Jumpa di Surga", "Tere Liye", 2016, 5),
    ("Buku Cinta", "Tere Liye", 2017, 6),
    ("Cinta dan Kesedihan", "Tere Liye", 2018, 4),
    ("Kisah Cinta di Ujung Jalan", "Tere Liye", 2019, 5),
    ("Cinta dan Harapan", "Tere Liye", 2020, 3),
    ("Kisah Cinta Sejati", "Tere Liye", 2021, 2),
    ("Cinta dalam Diam", "Tere Liye", 2022, 6),
    ("Cinta dan Kesedihan", "Tere Liye", 2023, 1)
        ]

        #data tuple anggota
        data_anggota = [
            ("Labib (admin)", 1415 , 'labibaja'),#admin
            ("Ahmad", 456, '1233'),#anggota
            ("Hasan", 789, '1232'),#anggota
        ]

        self.daftar_buku = [Buku(*data) for data in self.data_buku]  #menginisialisasikan data buku pada tupel
        self.daftar_anggota = [Anggota(*data) for data in data_anggota] #menginisialisasikan data anggota pada tupel

    def tambah_buku(self, buku):
      if anggota.id_anggota == 1415:
        self.daftar_buku.append(buku)
        print(f"Buku {buku.judul} berhasil ditambahkan ke perpustakaan.")
      else:
        print("Maaf, Anda tidak memiliki izin untuk menambahkan buku !.")

    def tambah_anggota(self, anggota):
        self.daftar_anggota.append(anggota)
        print(f"Selamat datang {anggota.nama}, Anda sekarang jadi anggota Indobook")

    def cari_anggota(self, id_anggota):
        for anggota in self.daftar_anggota:
            if anggota.id_anggota == id_anggota:
                return anggota
        return None

    def cari_buku(self, judul):
        for buku in self.daftar_buku:
            if buku.judul.lower() == judul.lower():
                return buku
        return None

    def tampilkan_daftar_buku(self):
        print("\nDaftar Buku:")
        table = PrettyTable()
        table.field_names = ["Judul", "Pengarang", "Tahun Terbit", "Stok"]

        self.daftar_buku.sort(key=lambda buku: buku.judul.lower())  # Mengurutkan berdasarkan judul dari A-Z

        for buku in self.daftar_buku:
            table.add_row([buku.judul, buku.penulis, buku.tahun_terbit, buku.stok])

        print(table)

    def tampilkan_daftar_anggota(self):
        print("\nDaftar Anggota:")
        for anggota in self.daftar_anggota:
            print(anggota)

def login():# fungsi login
    id_anggota = int(input("Masukkan ID Anggota: "))
    password = getpass.getpass("Masukkan Password: ")
    anggota = perpustakaan.cari_anggota(id_anggota)
    if anggota and anggota.password == password:
        print("Login berhasil!")
        return anggota
    else:
        print("Login gagal. ID Anggota atau password salah.🙈")
        return None

def registrasi():#fungsi registrasi
    nama = input("Masukkan Nama: ")
    id_anggota = int(input("Masukkan ID Anggota: "))
    password = getpass.getpass("Masukkan Password: ")
    anggota = Anggota(nama, id_anggota, password)
    perpustakaan.tambah_anggota(anggota)
    print("Registrasi berhasil!")
    return anggota

perpustakaan = Perpustakaan()


while True: #perkondisian while True
    print("\n=============================================")
    print("\n===Selamat Datang di Perpustakaan Indobook===")
    print("\n=============================================")
    print(" === Silahkan login/registrasi dahulu yaa ===")
    print("=============================================")
    print("1. Login")
    print("2. Registrasi")
    print("3. Keluar")

    pilihan = input("Pilih menu (1-3): ")

    if pilihan == "1":#pilihan untuk menu tampilan awal
        anggota = login()
        if anggota:
            while True:#perkondisian while True ketika login berhasil
                print("\n=== Menu Utama ===")
                print("1. Pinjam Buku")
                print("2. Kembalikan Buku")
                print("3. Tambah buku")
                print("4. Tampilkan Daftar Buku")
                print("5. Tampilkan Daftar Anggota")
                print("6. Logout")

                pilihan = input("Pilih menu (1-6): ")

                if pilihan == "1":
                    perpustakaan.tampilkan_daftar_buku()
                    judul_buku = input("\nMasukkan judul buku yang ingin dipinjam: ")
                    buku = perpustakaan.cari_buku(judul_buku)
                    if buku:
                        anggota.pinjam_buku(buku)
                    else:
                        print("Maaf, Buku tidak ditemukan.")
                elif pilihan == "2":
                    judul_buku = input("Masukkan judul buku yang dikembalikan: ")
                    buku = perpustakaan.cari_buku(judul_buku)
                    if buku:
                        anggota.kembalikan_buku(buku)
                    else:
                        print("Maaf, Buku tidak ditemukan.")
                elif pilihan == "3":
                    judul = input("Masukkan judul buku: ")
                    penulis = input("Masukkan nama penulis: ")
                    tahun_terbit = int(input("Masukkan tahun terbit: "))
                    stok = int(input("Masukkan stok buku: "))
                    buku = Buku(judul, penulis, tahun_terbit, stok)
                    perpustakaan.tambah_buku(buku)
                elif pilihan == "4":
                    perpustakaan.tampilkan_daftar_buku()
                elif pilihan == "5":
                    perpustakaan.tampilkan_daftar_anggota()
                elif pilihan == "6":
                    print("Logout berhasil.")
                    break
                else:
                    print("Pilihan tidak valid. Silakan coba lagi.🙈")
    elif pilihan == "2":
        registrasi()
    elif pilihan == "3":
        print("\n==Terima kasih telah berkunjung ke Indobook.=")
        break
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")