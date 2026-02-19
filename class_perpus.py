class Buku: 
    def __init__(self, judul, pengarang, tahun, stok):
        self.judul_buku = judul
        self.pengarang = pengarang
        self.tahun_terbit = tahun  
        self.jumlah_tersedia = stok

    def info_detail(self): # menampilkan info buku yang sudah terdaftar
        print(f"BUKU: {self.judul_buku} ({self.tahun_terbit}) by {self.pengarang} | Stok: {self.jumlah_tersedia}")

    def kurangi_stok(self): # mengurangi stok buku
        if self.jumlah_tersedia > 0:
            self.jumlah_tersedia -= 1
            return True
        else:
            print(f"Stok buku '{self.judul_buku}' habis!")
            return False

    def tambah_stok(self): # menambahkan stok buku
        self.jumlah_tersedia += 1


class Mahasiswa: 
    def __init__(self, nama, nim, prodi):
        self.nama_lengkap = nama
        self.nim_mahasiswa = nim
        self.prodi = prodi 
        self.buku_dipinjam = []

    def info_mahasiswa(self): # menampilkan info mahasiswa yang sudah terdaftar
        print(f"NAMA: {self.nama_lengkap} ({self.nim_mahasiswa}) - {self.prodi}")
        if self.buku_dipinjam:
            print("Sedang meminjam:")
            for b in self.buku_dipinjam:
                print(f" - {b.judul_buku}")
        else:
            print("Tidak ada pinjaman")

    def simpan_buku(self, buku): # mahasiswa meminjam buku
        self.buku_dipinjam.append(buku)
    
    def lepas_buku(self, buku): # mahasiswa mengembalikan buku
        if buku in self.buku_dipinjam:
            self.buku_dipinjam.remove(buku)


class Sistem:
    def __init__(self, nama_perpus):
        self.nama_perpus = nama_perpus
        self.list_koleksi = []
        self.data_peminjam = []

    def input_buku_baru(self, buku): # sistem menambahkan buku ke daftar
        self.list_koleksi.append(buku)
        print(f"SISTEM: Buku '{buku.judul_buku}' masuk katalog.")

    def daftar_member(self, mahasiswa): # sistem menambahkan mahasiswa ke daftar mahasiswa
        self.data_peminjam.append(mahasiswa)
        print(f"SISTEM: Mahasiswa '{mahasiswa.nama_lengkap}' terdaftar.")

    def transaksi_pinjam(self, mahasiswa, buku): # sistem mengatur skenario peminjaman
        print(f"\n--- Transaksi Peminjaman: {mahasiswa.nama_lengkap} ---")
        if buku in self.list_koleksi:
            if buku.kurangi_stok():
                mahasiswa.simpan_buku(buku)
                print(f"Berhasil meminjam '{buku.judul_buku}'.")
            else:
                print("Gagal: Stok habis.")
        else:
            print("Gagal: Buku tidak dikenali.")

    def transaksi_kembali(self, mahasiswa, buku): # sistem mengatur skenario pengembalian
        print(f"\n--- Transaksi Pengembalian: {mahasiswa.nama_lengkap} ---")
        if buku in mahasiswa.buku_dipinjam:
            mahasiswa.lepas_buku(buku)
            buku.tambah_stok()
            print(f"Buku '{buku.judul_buku}' telah dikembalikan.")
        else:
            print("Gagal: Mahasiswa ini tidak meminjam buku tersebut.")