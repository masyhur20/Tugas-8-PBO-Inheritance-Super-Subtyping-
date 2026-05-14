### SISTEM PELAYANAN SPBU PASTI PAS ###

### NAMA    : M. MUSTHOFA MASYHUR           DOSEN PENGAMPU  : MUHAMMAD AFFANDES, S.T, M.T.
### NIM     : 12550111055                   MATA KULIAH     : PEMROGRAMAN BERORIENTASI OBJEK
### KELAS   : B                             TUGAS           : 8

# --- Isi dari file pegawai.py ---

class Pegawai:
    """Kelas tunggal untuk mencatat data staf yang melayani transaksi."""
    
    def __init__(self, id_pegawai: str, nama: str, shift: str):
        # Enkapsulasi data dasar
        self.__id_pegawai = id_pegawai
        self.__nama = nama
        # Atribut shift langsung digabungkan di sini
        self.shift = shift

    # Getter untuk mengakses data privat dengan aman
    @property
    def id_pegawai(self):
        return self.__id_pegawai

    @property
    def nama(self):
        return self.__nama

    def get_info(self) -> str:
        """Mengembalikan info pegawai untuk dicetak di struk."""
        return f"Dilayani oleh: {self.nama} ({self.id_pegawai}) | Shift: {self.shift}"