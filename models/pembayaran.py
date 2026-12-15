class Pembayaran:

    def __init__(self, id_pembayaran, id_pendaftaran, jumlah, tanggal_bayar, status="Belum Lunas"):
        self.__id_pembayaran = id_pembayaran
        self.__id_pendaftaran = id_pendaftaran
        self.__jumlah = jumlah
        self.__tanggal_bayar = tanggal_bayar
        self.__status = status

    @property
    def id_pembayaran(self):
        return self.__id_pembayaran

    @property
    def id_pendaftaran(self):
        return self.__id_pendaftaran

    @property
    def jumlah(self):
        return self.__jumlah

    @property
    def tanggal_bayar(self):
        return self.__tanggal_bayar

    @property
    def status(self):
        return self.__status

    def ubah_status(self, status_baru):
        status_valid = ["Belum Lunas", "Lunas"]

        if status_baru not in status_valid:
            raise ValueError("Status pembayaran tidak valid")

        self.__status = status_baru

    def tampilkan_info(self):
        return (
            f"ID Pembayaran: {self.id_pembayaran}\n"
            f"ID Pendaftaran: {self.id_pendaftaran}\n"
            f"Jumlah: Rp{self.jumlah:,.0f}\n"
            f"Tanggal Bayar: {self.tanggal_bayar}\n"
            f"Status: {self.status}"
        )
