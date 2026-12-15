import hashlib
from models.pengguna import Admin, Peserta, Instruktur


class Autentikasi:

    def __init__(self, penyimpanan):
        self.penyimpanan = penyimpanan

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def buat_admin_awal(self, nama, username, password):
        data_pengguna = self.penyimpanan.baca_data("pengguna.csv")

        for data in data_pengguna:
            if data["role"] == "admin":
                return False

        id_pengguna = "A001"

        data_baru = {
            "id_pengguna": id_pengguna,
            "nama": nama,
            "username": username,
            "password": self.hash_password(password),
            "role": "admin"
        }

        self.penyimpanan.tambah_data("pengguna.csv", data_baru)
        return True

    def registrasi_peserta(self, nama, username, password, no_hp, alamat):
        data_pengguna = self.penyimpanan.baca_data("pengguna.csv")

        if not nama or not username or not password:
            raise ValueError("Nama, username, dan password wajib diisi")

        for data in data_pengguna:
            if data["username"] == username:
                raise ValueError("Username sudah digunakan")

        id_pengguna = f"P{len(data_pengguna) + 1:03d}"

        data_baru = {
            "id_pengguna": id_pengguna,
            "nama": nama,
            "username": username,
            "password": self.hash_password(password),
            "role": "peserta"
        }

        self.penyimpanan.tambah_data("pengguna.csv", data_baru)

        data_peserta = self.penyimpanan.baca_data("peserta.csv")
        id_peserta = f"P{len(data_peserta) + 1:03d}"

        detail_peserta = {
            "id_peserta": id_peserta,
            "id_pengguna": id_pengguna,
            "no_hp": no_hp,
            "alamat": alamat
        }

        self.penyimpanan.tambah_data("peserta.csv", detail_peserta)

        return Peserta(id_pengguna, nama, username, password)

    def tambah_instruktur(self, nama, username, password):
        data_pengguna = self.penyimpanan.baca_data("pengguna.csv")

        if not nama or not username or not password:
            raise ValueError("Nama, username, dan password wajib diisi")

        for data in data_pengguna:
            if data["username"] == username:
                raise ValueError("Username sudah digunakan")

        jumlah_instruktur = sum(
            1 for data in data_pengguna
            if data["role"] == "instruktur"
        )

        id_pengguna = f"I{jumlah_instruktur + 1:03d}"

        data_baru = {
            "id_pengguna": id_pengguna,
            "nama": nama,
            "username": username,
            "password": self.hash_password(password),
            "role": "instruktur"
        }

        self.penyimpanan.tambah_data("pengguna.csv", data_baru)

        return Instruktur(id_pengguna, nama, username, password)

    def login(self, username, password):
        data_pengguna = self.penyimpanan.baca_data("pengguna.csv")

        for data in data_pengguna:
            if data["username"] == username:
                password_hash = self.hash_password(password)

                if data["password"] != password_hash:
                    return None

                role = data["role"]

                if role == "admin":
                    return Admin(
                        data["id_pengguna"],
                        data["nama"],
                        username,
                        password
                    )

                elif role == "peserta":
                    return Peserta(
                        data["id_pengguna"],
                        data["nama"],
                        username,
                        password
                    )

                elif role == "instruktur":
                    return Instruktur(
                        data["id_pengguna"],
                        data["nama"],
                        username,
                        password
                    )

        return None
