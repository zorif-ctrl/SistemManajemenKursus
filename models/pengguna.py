from abc import ABC, abstractmethod


class Pengguna(ABC):

    def __init__(self, id_pengguna, nama, username, password):
        self.__id_pengguna = id_pengguna
        self.__nama = nama
        self.__username = username
        self.__password = password

    @property
    def id_pengguna(self):
        return self.__id_pengguna

    @property
    def nama(self):
        return self.__nama

    @property
    def username(self):
        return self.__username

    @property
    def role(self):
        return self.__class__.__name__.lower()

    def cek_password(self, password):
        return self.__password == password

    @abstractmethod
    def hak_akses(self):
        pass


class Admin(Pengguna):

    def hak_akses(self):
        return "Mengelola seluruh data kursus"


class Peserta(Pengguna):

    def hak_akses(self):
        return "Melihat kelas dan melakukan pendaftaran"


class Instruktur(Pengguna):

    def hak_akses(self):
        return "Melihat kelas dan mengelola absensi"
