from storage.penyimpanan_csv import PenyimpananCSV
from services.autentikasi import Autentikasi
from services.manajemen_kursus import ManajemenKursus


def tampilkan_kelas(manajemen):
    daftar_kelas = manajemen.lihat_kelas()

    if not daftar_kelas:
        print("\nBelum ada kelas yang tersedia.")
        return

    print("\n===== DAFTAR KELAS =====")

    for kelas in daftar_kelas:
        print("----------------------")
        print(kelas.tampilkan_info())


def menu_admin(pengguna, penyimpanan, auth, manajemen):
    while True:
        print("\n===== MENU ADMIN =====")
        print("1. Tambah instruktur")
        print("2. Tambah kelas")
        print("3. Lihat daftar kelas")
        print("4. Lihat pendaftaran")
        print("5. Lihat pembayaran")
        print("0. Logout")

        pilihan = input("Pilih menu: ")

        try:
            if pilihan == "1":
                nama = input("Nama instruktur: ")
                username = input("Username: ")
                password = input("Password: ")

                auth.tambah_instruktur(nama, username, password)
                print("Instruktur berhasil ditambahkan.")

            elif pilihan == "2":
                tampilkan_kelas(manajemen)

                nama_kelas = input("\nNama kelas: ")
                id_instruktur = input("ID instruktur: ")
                jadwal = input("Jadwal kelas: ")
                biaya = float(input("Biaya kelas: "))

                manajemen.tambah_kelas(
                    pengguna,
                    nama_kelas,
                    id_instruktur,
                    jadwal,
                    biaya
                )

                print("Kelas berhasil ditambahkan.")

            elif pilihan == "3":
                tampilkan_kelas(manajemen)

            elif pilihan == "4":
                data = penyimpanan.baca_data("pendaftaran.csv")

                if not data:
                    print("\nBelum ada pendaftaran.")
                else:
                    print("\n===== DAFTAR PENDAFTARAN =====")

                    for baris in data:
                        print(baris)

            elif pilihan == "5":
                data = penyimpanan.baca_data("pembayaran.csv")

                if not data:
                    print("\nBelum ada pembayaran.")
                else:
                    print("\n===== DAFTAR PEMBAYARAN =====")

                    for baris in data:
                        print(baris)

            elif pilihan == "0":
                print("Logout berhasil.")
                break

            else:
                print("Pilihan tidak tersedia.")

        except (ValueError, PermissionError) as error:
            print("Gagal:", error)


def menu_peserta(pengguna, penyimpanan, manajemen):
    while True:
        print("\n===== MENU PESERTA =====")
        print("1. Lihat daftar kelas")
        print("2. Daftar kelas")
        print("3. Lihat status pendaftaran")
        print("4. Bayar kelas")
        print("0. Logout")

        pilihan = input("Pilih menu: ")

        try:
            if pilihan == "1":
                tampilkan_kelas(manajemen)

            elif pilihan == "2":
                tampilkan_kelas(manajemen)

                id_kelas = input("\nMasukkan ID kelas: ")

                pendaftaran = manajemen.daftar_kelas(
                    pengguna,
                    id_kelas
                )

                print("Pendaftaran berhasil.")
                print("ID Pendaftaran:", pendaftaran.id_pendaftaran)
                print("Status:", pendaftaran.status)

            elif pilihan == "3":
                data_peserta = penyimpanan.baca_data("peserta.csv")

                id_peserta = None

                for data in data_peserta:
                    if data["id_pengguna"] == pengguna.id_pengguna:
                        id_peserta = data["id_peserta"]
                        break

                data_pendaftaran = penyimpanan.baca_data(
                    "pendaftaran.csv"
                )

                data_kelas = penyimpanan.baca_data("kelas.csv")
                data_pembayaran = penyimpanan.baca_data("pembayaran.csv")

                ditemukan = False

                print("\n===== STATUS PENDAFTARAN =====")

                for data in data_pendaftaran:
                    if data["id_peserta"] == id_peserta:
                        ditemukan = True

                        print("----------------------")
                        print("ID Pendaftaran:", data["id_pendaftaran"])
                        print("ID Kelas:", data["id_kelas"])
                        print("Status:", data["status"])

                        for kelas in data_kelas:
                            if kelas["id_kelas"] == data["id_kelas"]:
                                print("Nama Kelas:", kelas["nama_kelas"])
                                break

                        status_bayar = "Belum Lunas"

                        for bayar in data_pembayaran:
                            if (
                                bayar["id_pendaftaran"]
                                == data["id_pendaftaran"]
                            ):
                                status_bayar = bayar["status"]
                                break

                        print("Pembayaran:", status_bayar)

                if not ditemukan:
                    print("Kamu belum mendaftar kelas.")

            elif pilihan == "4":
                data_peserta = penyimpanan.baca_data("peserta.csv")

                id_peserta = None

                for data in data_peserta:
                    if data["id_pengguna"] == pengguna.id_pengguna:
                        id_peserta = data["id_peserta"]
                        break

                data_pendaftaran = penyimpanan.baca_data(
                    "pendaftaran.csv"
                )

                data_kelas = penyimpanan.baca_data("kelas.csv")
                data_pembayaran = penyimpanan.baca_data("pembayaran.csv")

                pendaftaran_belum_bayar = []

                print("\n===== PENDAFTARAN BELUM DIBAYAR =====")

                for data in data_pendaftaran:
                    if (
                        data["id_peserta"] == id_peserta
                        and data["status"] == "Menunggu"
                    ):
                        sudah_bayar = any(
                            bayar["id_pendaftaran"] == data["id_pendaftaran"]
                            for bayar in data_pembayaran
                        )

                        if not sudah_bayar:
                            for kelas in data_kelas:
                                if kelas["id_kelas"] == data["id_kelas"]:
                                    pendaftaran_belum_bayar.append(data)

                                    print("----------------------")
                                    print("ID Pendaftaran:", data["id_pendaftaran"])
                                    print("Nama Kelas:", kelas["nama_kelas"])
                                    print("Biaya: Rp", kelas["biaya"])

                                    break

                if not pendaftaran_belum_bayar:
                    print("Tidak ada pendaftaran yang perlu dibayar.")
                    continue

                id_pendaftaran = input(
                    "\nMasukkan ID pendaftaran yang ingin dibayar: "
                )

                jumlah = float(input("Masukkan jumlah pembayaran: "))

                pembayaran = manajemen.bayar_peserta(
                    pengguna,
                    id_pendaftaran,
                    jumlah
                )

                print("\nPembayaran berhasil!")
                print("ID Pembayaran:", pembayaran.id_pembayaran)
                print("Jumlah: Rp", pembayaran.jumlah)
                print("Status:", pembayaran.status)
                print("Status pendaftaran: Diterima")

            elif pilihan == "0":
                print("Logout berhasil.")
                break

            else:
                print("Pilihan tidak tersedia.")

        except (ValueError, PermissionError) as error:
            print("Gagal:", error)


def menu_instruktur(pengguna, penyimpanan, manajemen):
    while True:
        print("\n===== MENU INSTRUKTUR =====")
        print("1. Lihat kelas yang diajar")
        print("2. Catat absensi")
        print("0. Logout")

        pilihan = input("Pilih menu: ")

        try:
            if pilihan == "1":
                data_kelas = penyimpanan.baca_data("kelas.csv")

                print("\n===== KELAS YANG DIAJAR =====")

                ditemukan = False

                for data in data_kelas:
                    if data["id_instruktur"] == pengguna.id_pengguna:
                        ditemukan = True
                        print("----------------------")
                        print("ID Kelas:", data["id_kelas"])
                        print("Nama Kelas:", data["nama_kelas"])
                        print("Jadwal:", data["jadwal"])

                if not ditemukan:
                    print("Kamu belum memiliki kelas.")

            elif pilihan == "2":
                id_pendaftaran = input("ID pendaftaran peserta: ")
                print("Keterangan: Hadir, Izin, Sakit, atau Alfa")
                keterangan = input("Masukkan keterangan: ")

                absensi = manajemen.catat_absensi(
                    pengguna,
                    id_pendaftaran,
                    keterangan
                )

                print("Absensi berhasil dicatat.")
                print("ID Absensi:", absensi.id_absensi)

            elif pilihan == "0":
                print("Logout berhasil.")
                break

            else:
                print("Pilihan tidak tersedia.")

        except (ValueError, PermissionError) as error:
            print("Gagal:", error)


def main():
    penyimpanan = PenyimpananCSV()
    auth = Autentikasi(penyimpanan)
    manajemen = ManajemenKursus(penyimpanan)

    data_pengguna = penyimpanan.baca_data("pengguna.csv")

    admin_ada = any(
        data["role"] == "admin"
        for data in data_pengguna
    )

    if not admin_ada:
        print("===== PEMBUATAN AKUN ADMIN PERTAMA =====")

        nama = input("Nama admin: ")
        username = input("Username admin: ")
        password = input("Password admin: ")

        auth.buat_admin_awal(nama, username, password)

        print("Akun admin berhasil dibuat.")

    while True:
        print("\n===== SISTEM MANAJEMEN KURSUS =====")
        print("1. Login")
        print("2. Registrasi peserta")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        try:
            if pilihan == "1":
                username = input("Username: ")
                password = input("Password: ")

                pengguna = auth.login(username, password)

                if pengguna is None:
                    print("Username atau password salah.")
                    continue

                print("\nLogin berhasil.")
                print("Selamat datang,", pengguna.nama)
                print("Role:", pengguna.role)

                if pengguna.role == "admin":
                    menu_admin(
                        pengguna,
                        penyimpanan,
                        auth,
                        manajemen
                    )

                elif pengguna.role == "peserta":
                    menu_peserta(
                        pengguna,
                        penyimpanan,
                        manajemen
                    )

                elif pengguna.role == "instruktur":
                    menu_instruktur(
                        pengguna,
                        penyimpanan,
                        manajemen
                    )

            elif pilihan == "2":
                print("\n===== REGISTRASI PESERTA =====")

                nama = input("Nama lengkap: ")
                username = input("Username: ")
                password = input("Password: ")
                no_hp = input("Nomor HP: ")
                alamat = input("Alamat: ")

                auth.registrasi_peserta(
                    nama,
                    username,
                    password,
                    no_hp,
                    alamat
                )

                print("Registrasi akun berhasil.")
                print("Silakan login menggunakan akun kamu.")

            elif pilihan == "0":
                print("Terima kasih telah menggunakan sistem.")
                break

            else:
                print("Pilihan tidak tersedia.")

        except (ValueError, PermissionError) as error:
            print("Gagal:", error)


if __name__ == "__main__":
    main()
