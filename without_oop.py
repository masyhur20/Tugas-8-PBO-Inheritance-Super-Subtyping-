### SISTEM PELAYANAN SPBU PASTI PAS ###

### NAMA    : M. MUSTHOFA MASYHUR           DOSEN PENGAMPU  : MUHAMMAD AFFANDES, S.T, M.T.
### NIM     : 12550111055                   MATA KULIAH     : PEMROGRAMAN BERORIENTASI OBJEK
### KELAS   : B                             TUGAS           : 8

riwayat_transaksi = []

print("\n=== SPBU PASTI PAS ===")
print("14.282.201")
print("Jl. Raya, Km. 10")

while True:
    print("\nMENU TRANSAKSI:")
    print("1. Subsidi")
    print("2. Non-Subsidi")
    print("3. Lihat Riwayat Transaksi")
    print("4. Keluar")

    # Memberikan Opsi kepada user.
    try: # Kumpulan variabel yg kemungkinan akan terjadinya error.
        opsi = int(input("Pilih Menu (1-4): ")) # User memasukkan angka pilihannya.

    except ValueError: # Penanganan Error bila User menginput huruf.
        print(f"Error: Input harus berupa angka!!!")
    
    except ZeroDivisionError: # Penanganan Error bila User belum menginput sama sekali.
        print(f"Error: Belum ada nilai yang dimasukkan")
    
    except Exception as e: # Penanganan Error bila tidak diketahui.
        print(f"Terjadi error, yaitu: {e}")

    # Jika yang dipilih Menu 1
    # Menggunakan perulangan if.
    if opsi == 1: 
        # Menggunakan perulangan while True.
        while True: # Agar program tidak kembali ke menu sampai User menginput 'back'.
            print(" ")
            nopol_subsidi = str(input("Masukkan Nomor Polisi (Contoh: B 1234 ABC): ")).upper() # User memasukkan nomor polisi.
            if nopol_subsidi.lower() == 'back': # Jika User memasukkan 'back', maka program akan kembali ke menu utama.
                break
            
            jenis_bbm_subsidi = [
                [1, 'Pertalite'],
                [2, 'Solar'],
                [3, 'Bio Solar']
            ]
            print("Jenis BBM Subsidi:")
            for bbm in jenis_bbm_subsidi:
                print(f"{bbm[0]}. {bbm[1]}")

            try:
                input_bbm_subsidi = int(input(f"{'Pilih Jenis BBM (1-3):'} "))
                if input_bbm_subsidi not in [1, 2, 3]:
                    print("Error: Pilihan tidak valid!!!")
                    break

                else:
                    input_liter_subsidi = float(input("Masukkan Jumlah Liter: "))
                    if input_bbm_subsidi == 1:
                        harga_per_liter = 10000
                        total_bayar = input_liter_subsidi * harga_per_liter
                        print(f"Total Bayar untuk Pertalite: Rp{total_bayar:,.0f}")

                    elif input_bbm_subsidi == 2:
                        harga_per_liter = 5000
                        total_bayar = input_liter_subsidi * harga_per_liter
                        print(f"Total Bayar untuk Solar: Rp{total_bayar:,.0f}")

                    elif input_bbm_subsidi == 3:
                        harga_per_liter = 6800
                        total_bayar = input_liter_subsidi * harga_per_liter
                        print(f"Total Bayar untuk Bio Solar: Rp{total_bayar:,.0f}")

                    else:
                        if input_liter_subsidi <= 0:
                            print("Error: Jumlah liter harus lebih besar dari 0!!!")
                            continue
                        
            except ValueError:
                print("Error: Input harus berupa angka!!!")
                continue

            else: # Jika User memasukkan nomor polisi, maka program akan memprosesnya.
                print(f"Transaksi Subsidi untuk {nopol_subsidi} dengan jumlah {input_liter_subsidi} liter berhasil diproses.")
                riwayat_transaksi.append(f"Subsidi: {nopol_subsidi} - Liter: {input_liter_subsidi} - Total: Rp{total_bayar:,.0f}") # Menambahkan transaksi ke riwayat transaksi.

    if opsi == 2: 
        # Menggunakan perulangan while True.
        while True: # Agar program tidak kembali ke menu sampai User menginput 'back'.
            print(" ")
            nopol_non_subsidi = str(input("Masukkan Nomor Polisi (Contoh: B 1234 ABC): ")).upper() # User memasukkan nomor polisi.
            if nopol_non_subsidi.lower() == 'back': # Jika User memasukkan 'back', maka program akan kembali ke menu utama.
                break
            
            jenis_bbm_non_subsidi = [
                [1, 'Pertamax 92'],
                [2, 'Pertamax Turbo 98'],
                [3, 'Pertamina Dex'],
                [4, 'Dexlite'],
            ]

            print("Jenis BBM Non-Subsidi:")
            for bbm in jenis_bbm_non_subsidi:
                print(f"{bbm[0]}. {bbm[1]}")

            try:
                input_bbm_non_subsidi = int(input(f"{'Pilih Jenis BBM (1-4):'} "))
                if input_bbm_non_subsidi not in [1, 2, 3, 4]:
                    print("Error: Pilihan tidak valid!!!")
                    break

                else:
                    input_liter_non_subsidi = float(input("Masukkan Jumlah Liter: "))
                    if input_bbm_non_subsidi == 1:
                        harga_per_liter = 12900
                        total_bayar = input_liter_non_subsidi * harga_per_liter
                        print(f"Total Bayar untuk Pertamax 92: Rp{total_bayar:,.0f}")

                    elif input_bbm_non_subsidi == 2:
                        harga_per_liter = 20750
                        total_bayar = input_liter_non_subsidi * harga_per_liter
                        print(f"Total Bayar untuk Pertamax Turbo 98: Rp{total_bayar:,.0f}")

                    elif input_bbm_non_subsidi == 3:
                        harga_per_liter = 29100
                        total_bayar = input_liter_non_subsidi * harga_per_liter
                        print(f"Total Bayar untuk Pertamina Dex: Rp{total_bayar:,.0f}")

                    elif input_bbm_non_subsidi == 4:
                        harga_per_liter = 27150
                        total_bayar = input_liter_non_subsidi * harga_per_liter
                        print(f"Total Bayar untuk Dexlite: Rp{total_bayar:,.0f}")

                    else:
                        if input_liter_non_subsidi <= 0:
                            print("Error: Jumlah liter harus lebih besar dari 0!!!")
                            continue
                        
            except ValueError:
                print("Error: Input harus berupa angka!!!")
                continue

            else: # Jika User memasukkan nomor polisi, maka program akan memprosesnya.
                print(f"Transaksi Non-Subsidi untuk {nopol_non_subsidi} dengan jumlah {input_liter_non_subsidi} liter berhasil diproses.")
                riwayat_transaksi.append(f"Non-Subsidi: {nopol_non_subsidi} - Liter: {input_liter_non_subsidi} - Total: Rp{total_bayar:,.0f}") # Menambahkan transaksi ke riwayat transaksi.

    if opsi == 3:
        print("\n=== RIWAYAT TRANSAKSI ===")
        if not riwayat_transaksi:
            print("Belum ada transaksi hari ini.")
        else:
            for i, trx in enumerate(riwayat_transaksi, 1):
                print(f"{i}. {trx}")

    if opsi == 4:
        print("Terima kasih telah menggunakan layanan SPBU Pasti Pas. Sampai jumpa!")
        break    
