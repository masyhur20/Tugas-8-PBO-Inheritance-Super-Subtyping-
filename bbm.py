### SISTEM PELAYANAN SPBU PASTI PAS ###

### NAMA    : M. MUSTHOFA MASYHUR           DOSEN PENGAMPU  : MUHAMMAD AFFANDES, S.T, M.T.
### NIM     : 12550111055                   MATA KULIAH     : PEMROGRAMAN BERORIENTASI OBJEK
### KELAS   : B                             TUGAS           : 8

class BBM:
    """Kelas untuk merepresentasikan jenis BBM dan harganya."""
    
    def __init__(self):
        # Data jenis BBM dan harga per liter
        self.__daftar_bbm_ = {
            "Subsidi": {
            1: {"jenis": "Pertalite", "harga": 10000},
            2: {"jenis": "Solar", "harga": 5000},
            3: {"jenis": "Bio Solar", "harga": 6800},
            },

            "Non-Subsidi": {
            1: {"jenis": "Pertamax 92", "harga": 12900},
            2: {"jenis": "Pertamax Turbo", "harga": 20750},
            3: {"jenis": "Pertamina Dex", "harga": 29100},
            4: {"jenis": "Dexlite", "harga": 27150},
            }
        }

    def tampilkan_katalog(self, kategori: str):
        """Menampilkan katalog BBM berdasarkan jenis transaksi."""
        print(f"\nJenis BBM: {kategori.upper()}")
        data_bbm = self.__daftar_bbm_.get(kategori)

        if not data_bbm:
            print(f"Jenis BBM '{kategori}' tidak ditemukan.")
            return
        
        for kode, info in data_bbm.items():
            print(f"{kode}. {info['jenis']} - Rp{info['harga']:,}")

    def ambil_data_bbm(self, kategori: str, kode: int):
        """Mengambil data BBM berdasarkan kategori dan kode."""
        data_bbm = self.__daftar_bbm_.get(kategori)
        return data_bbm.get(kode, None)