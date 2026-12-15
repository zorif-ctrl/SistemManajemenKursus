
from storage.penyimpanan_csv import PenyimpananCSV
from services.manajemen_kursus import ManajemenKursus

penyimpanan = PenyimpananCSV()
manajemen = ManajemenKursus(penyimpanan)

print("Manajemen Kursus berhasil dibuat")

daftar_kelas = manajemen.lihat_kelas()

print("Jumlah kelas:", len(daftar_kelas))
