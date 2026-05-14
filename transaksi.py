### SISTEM PELAYANAN SPBU PASTI PAS ###

### NAMA    : M. MUSTHOFA MASYHUR           DOSEN PENGAMPU  : MUHAMMAD AFFANDES, S.T, M.T.
### NIM     : 12550111055                   MATA KULIAH     : PEMROGRAMAN BERORIENTASI OBJEK
### KELAS   : B                             TUGAS           : 8

class TransaksiSPBU:
    """Kelas Induk (Blueprint) untuk semua jenis transaksi."""
    def __init__(self, jenis_bbm: str, liter: float, harga_per_liter: float, nopol: str):
        self.jenis_bbm = jenis_bbm
        self.liter = liter
        self.harga_per_liter = harga_per_liter
        self.nopol = nopol
        self.total_bayar = self.liter * self.harga_per_liter

    def get_info(self) -> str:
        return f"{self.jenis_bbm} ({self.liter}L) - Rp{self.total_bayar:,.0f}"

class TransaksiSubsidi(TransaksiSPBU):
    """Subclass untuk transaksi subsidi (wajib plat nomor)."""
    def __init__(self, jenis_bbm: str, liter: float, harga_per_liter: float, nopol: str):
        super().__init__(jenis_bbm, liter, harga_per_liter, nopol)

    def get_info(self) -> str:
        # Overriding untuk menambahkan informasi Nopol
        return f"[SUBSIDI] Nopol: {self.nopol} | {super().get_info()}"

class TransaksiNonSubsidi(TransaksiSPBU):
    """Subclass untuk transaksi non-subsidi."""
    def __init__(self, jenis_bbm: str, liter: float, harga_per_liter: float, nopol: str):
        super().__init__(jenis_bbm, liter, harga_per_liter, nopol)

    def get_info(self) -> str:
        return f"[NON-SUBSIDI] Nopol: {self.nopol} | {super().get_info()}"
    
