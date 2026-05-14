### SISTEM PELAYANAN SPBU PASTI PAS ###

### NAMA    : M. MUSTHOFA MASYHUR           DOSEN PENGAMPU  : MUHAMMAD AFFANDES, S.T, M.T.
### NIM     : 12550111055                   MATA KULIAH     : PEMROGRAMAN BERORIENTASI OBJEK
### KELAS   : B                             TUGAS           : 8

# --- Isi dari file inventori_service.py ---

# Mengimpor blueprint transaksi dari file transaksi.py yang baru saja kamu buat
from transaksi import TransaksiSPBU

class InventoriService:
    """Kelas pengelola (mesin) yang menangani riwayat dan penyimpanan data SPBU."""
    
    def __init__(self):
        # ENKAPSULASI: Kita menyembunyikan list riwayat menggunakan __ (double underscore)
        # Agar datanya tidak bisa dihapus atau diubah sembarangan dari luar kelas
        self.__riwayat_transaksi = [] 

    def simpan_transaksi(self, transaksi: TransaksiSPBU):
        """Menerima dan menyimpan objek transaksi ke dalam memori."""
        self.__riwayat_transaksi.append(transaksi)
        print("[SUKSES] Transaksi berhasil disimpan ke sistem pusat.")

    def tampilkan_riwayat(self):
        """Mencetak semua struk yang ada di dalam buku riwayat."""
        print("\n=== RIWAYAT TRANSAKSI ===")
        if not self.__riwayat_transaksi:
            print("Belum ada transaksi hari ini.")
        else:
            for i, trx in enumerate(self.__riwayat_transaksi, 1):
                # POLIMORFISME: Sistem cukup memanggil get_info()
                # Teks yang keluar akan otomatis menyesuaikan (Subsidi/Non-Subsidi)
                print(f"{i}. {trx.get_info()}")