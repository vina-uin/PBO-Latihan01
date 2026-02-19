from class_perpus import Buku, Mahasiswa, Sistem

# Inisialisasi sistem
print("=== PERPUSTAKAAN UIN SUSKA ===")
perpus = Sistem ("Perpustakaan UIN Suska Riau")

# Membuat objek buku
buku1 = Buku("Aljabar Linear", "Rinaldi Munir", 2020, 6)
buku2 = Buku("Algoritma Pemrograman", "M. Sjukani", 2019, 4)

# Mendaftarkan buku ke sistem
perpus.input_buku_baru(buku1)
perpus.input_buku_baru(buku2)

# Membuat objek mahasiswa 
mhs1 = Mahasiswa("Vina", "123001", "Informatika")
mhs2 = Mahasiswa("Fitri", "123002", "Sistem Informasi")

# Registrasi mahasiswa ke sistem
perpus.daftar_member(mhs1)
perpus.daftar_member(mhs2)

# Cek info awal buku dan mahasiswa
print("\n[INFO AWAL]")
print("\nDAFTAR BUKU")
buku1.info_detail()
buku2.info_detail()

print("\nDAFTAR MAHASISWA")
mhs1.info_mahasiswa()
mhs2.info_mahasiswa()

# Skenario peminjaman
perpus.transaksi_pinjam(mhs1, buku1)
perpus.transaksi_pinjam(mhs1, buku2)
perpus.transaksi_pinjam(mhs2, buku2)

# Cek info status buku dan mahasiswa setelah peminjaman
print("\n[SETELAH PINJAM]")
print("\nDAFTAR BUKU")
buku1.info_detail()
buku2.info_detail()

print("\nDAFTAR MAHASISWA")
mhs1.info_mahasiswa() 
mhs2.info_mahasiswa() 

# Skenario Pengembalian
perpus.transaksi_kembali(mhs1, buku1)
perpus.transaksi_kembali(mhs1, buku2)
perpus.transaksi_kembali(mhs2, buku2)

# Cek info akhir
print("\n[SETELAH KEMBALI]")
print("\nDAFTAR BUKU")
buku1.info_detail()
buku2.info_detail()

print("\nDAFTAR MAHASISWA")
mhs1.info_mahasiswa() 
mhs2.info_mahasiswa() 