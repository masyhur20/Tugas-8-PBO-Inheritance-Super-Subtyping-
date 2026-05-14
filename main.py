### SISTEM PELAYANAN SPBU PASTI PAS ###

### NAMA    : M. MUSTHOFA MASYHUR           DOSEN PENGAMPU  : MUHAMMAD AFFANDES, S.T, M.T.
### NIM     : 12550111055                   MATA KULIAH     : PEMROGRAMAN BERORIENTASI OBJEK
### KELAS   : B                             TUGAS           : 8

import time
import sys

# --- Isi dari file main.py ---
from pegawai import Pegawai
from transaksi import TransaksiSubsidi, TransaksiNonSubsidi
from inventori_service import InventoriService
from bbm import BBM

def proses_dengan_animasi(pesan="Sedang memproses", durasi=2, status_berhasil=True):
    simbol_spinner = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    waktu_selesai = time.time() + durasi
    i = 0
    while time.time() < waktu_selesai:
        sys.stdout.write(f"\r{pesan}... {simbol_spinner[i % len(simbol_spinner)]}")
        sys.stdout.flush() 
        time.sleep(0.1) 
        i += 1
    sys.stdout.write("\r" + " " * (len(pesan) + 15) + "\r")
    sys.stdout.flush()
    if status_berhasil:
        print(f"[BERHASIL] {pesan} selesai!")
    else:
        print(f"[GAGAL] {pesan} dibatalkan!")
    time.sleep(0.5)

def jalankan_sistem():
    sistem_spbu = InventoriService()  # Membuat instance dari InventoriService untuk mengelola transaksi
    pegawai_aktif = Pegawai("P001", "Zen", "Pagi")  # Contoh pegawai yang sedang bertugas

    katalog_bbm = BBM()  # Membuat instance dari kelas BBM untuk menampilkan katalog

    print ("\n=== SPBU PASTI PAS ===")
    print ("14.282.201 | Jl. Raya Bangkinang - Pekanbaru, Km. 10")
    
    print(pegawai_aktif.get_info())  # Menampilkan info pegawai yang sedang bertugas

    while True:
        print("\nMENU TRANSAKSI:")
        print("1. Subsidi")
        print("2. Non-Subsidi")
        print("3. Lihat Riwayat Transaksi")
        print("4. Keluar")

        try:
            opsi = int(input("Pilih Menu (1-4): "))
        except ValueError:
            print("Error: Input harus berupa angka!!!")
            continue
        except Exception as e:
            print(f"Terjadi error, yaitu: {e}")
            continue

        if opsi == 1:
            # Menggunakan perulangan while True.
            while True: # Agar program tidak kembali ke menu sampai User menginput 'back'.
                print("\n--- TRANSAKSI SUBSIDI ---")
                nopol_subsidi = str(input("Masukkan Nomor Polisi (Contoh: B 1234 ABC): ")).upper() # User memasukkan nomor polisi.
                if nopol_subsidi.lower() == 'back': # Jika User memasukkan 'back', maka program akan kembali ke menu utama.
                    break

                katalog_bbm.tampilkan_katalog("Subsidi") # Menampilkan katalog BBM subsidi menggunakan method dari kelas BBM.

                try:
                    input_bbm_subsidi = int(input(f"{'Pilih Jenis BBM (1-3):'} "))
                    data_bbm_subsidi = katalog_bbm.ambil_data_bbm("Subsidi", input_bbm_subsidi) # Mengambil data BBM berdasarkan input User.

                    if data_bbm_subsidi:
                        liter_subsidi = float(input("Masukkan jumlah liter: "))
                        if liter_subsidi <= 0:
                            proses_dengan_animasi("Memvalidasi input liter", durasi=1.5, status_berhasil=False)
                            print("Error: Jumlah liter harus lebih dari 0!!!")
                            continue

                        proses_dengan_animasi("Menyimpan transaksi ke server", durasi=2, status_berhasil=True)

                        transaksi_subsidi = TransaksiSubsidi(
                            jenis_bbm=data_bbm_subsidi['jenis'],
                            harga_per_liter=data_bbm_subsidi['harga'],
                            liter=liter_subsidi,
                            nopol=nopol_subsidi
                        )

                        sistem_spbu.simpan_transaksi(transaksi_subsidi) # Menyimpan transaksi subsidi ke dalam sistem.
                    else:
                        print("Error: Pilihan jenis BBM tidak valid!!!")
                except ValueError:
                    print("Error: Input harus berupa angka!!!")

        elif opsi == 2:
             while True: # Agar program tidak kembali ke menu sampai User menginput 'back'.
                print("\n--- TRANSAKSI NON-SUBSIDI ---")
                nopol_non_subsidi = str(input("Masukkan Nomor Polisi (Contoh: B 1234 ABC): ")).upper() # User memasukkan nomor polisi.
                if nopol_non_subsidi.lower() == 'back': # Jika User memasukkan 'back', maka program akan kembali ke menu utama.
                    break
            
                katalog_bbm.tampilkan_katalog("Non-Subsidi") # Menampilkan katalog BBM non-subsidi menggunakan method dari kelas BBM.

                try:
                    input_bbm_non_subsidi = int(input(f"{'Pilih Jenis BBM (1-4):'} "))
                    data_bbm_non_subsidi = katalog_bbm.ambil_data_bbm("Non-Subsidi", input_bbm_non_subsidi) # Mengambil data BBM berdasarkan input User.

                    if data_bbm_non_subsidi:
                        liter_non_subsidi = float(input("Masukkan jumlah liter: "))
                        if liter_non_subsidi <= 0:
                            proses_dengan_animasi("Memvalidasi input liter", durasi=1.5, status_berhasil=False)
                            print("Error: Jumlah liter harus lebih dari 0!!!")
                            continue

                        proses_dengan_animasi("Menyimpan transaksi ke server", durasi=2, status_berhasil=True)

                        transaksi_non_subsidi = TransaksiNonSubsidi(
                            jenis_bbm=data_bbm_non_subsidi['jenis'],
                            harga_per_liter=data_bbm_non_subsidi['harga'],
                            liter=liter_non_subsidi,
                            nopol=nopol_non_subsidi
                        )

                        sistem_spbu.simpan_transaksi(transaksi_non_subsidi) # Menyimpan transaksi non-subsidi ke dalam sistem.
                    
                    else:
                        print("Error: Pilihan jenis BBM tidak valid!!!")
                
                except ValueError:
                    proses_dengan_animasi("Memvalidasi input", durasi=1.5, status_berhasil=False)
                    print("Error: Input harus berupa angka!!!")


        elif opsi == 3:
                sistem_spbu.tampilkan_riwayat() # Menampilkan riwayat transaksi yang sudah disimpan di dalam sistem.

        elif opsi == 4:
            print("Terima kasih telah menggunakan layanan SPBU Pasti Pas. Sampai jumpa!")
            break

        else:
                print("Error: Pilihan menu tidak valid!!!")

if __name__ == "__main__":
    jalankan_sistem()