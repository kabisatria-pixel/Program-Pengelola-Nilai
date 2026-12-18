#Prompt :
#1. Buat file pengolah_nilai.py dengan empat fungsi:
#validasi_nilai(teks): mengembalikan nilai sebagai int jika teks berupa bilangan bulat 0
#sampai 100, selain itu mengembalikan None.
#tentukan_grade(nilai): sama seperti Sub-Bab B.
#rata_rata_kelas(data_nilai): dictionary nama ke nilai; 0 jika kosong.
#cetak_rekap(data_nilai): jika kosong cetak Belum ada data. Jika tidak, cetak === REKAP
#NILAI ===, satu baris per mahasiswa berformat Budi: 85 (A), lalu Rata-rata: 87.50.
#2. Program utama: dictionary data = {} dan menu berulang: 1. Tambah nilai, 2. Lihat rekap, 0.Keluar.
#3. Pilihan 1: minta nama dan nilai. Nilai divalidasi dengan validasi_nilai. Jika None cetak Nilai
#tidak valid, jika valid simpan ke dictionary dan cetak Budi tersimpan.
#4. Pilihan 2: panggil cetak_rekap(data).
#5. Pilihan lain selain 0, 1, 2: cetak Pilihan tidak valid.

# Mengembalikan nilai sebagai int jika teks berupa bilangan bulat 0-100, selain itu None.
def validasi_nilai(teks):
    teks = teks.strip()
    if teks.isdigit():
        nilai = int(teks)
        if 0 <= nilai <= 100:
            return nilai
    return None

# Menentukan grade huruf berdasarkan nilai angka (standar Sub-Bab B).
def tentukan_grade(nilai):
    if nilai >= 80:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 60:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"

#Menghitung rata-rata nilai kelas dari dictionary nama->nilai; 0 jika kosong.
def rata_rata_kelas(data_nilai):
    if not data_nilai:
        return 0
    return sum(data_nilai.values()) / len(data_nilai)

#Mencetak rekap nilai seluruh mahasiswa beserta rata-rata kelas.
def cetak_rekap(data_nilai):
    if not data_nilai:
        print("Belum ada data")
        return

    print("=== REKAP NILAI ===")
    for nama, nilai in data_nilai.items():
        grade = tentukan_grade(nilai)
        print(f"{nama}: {nilai} ({grade})")

    rata = rata_rata_kelas(data_nilai)
    print(f"Rata-rata: {rata:.2f}")

# Program utama dengan menu berulang untuk menambah nilai, melihat rekap, dan keluar.
def main():
    data = {}
    while True:
        print("\n=== MENU ===")
        print("1. Tambah nilai")
        print("2. Lihat rekap")
        print("3. Hapus nilai")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            nama = input("Masukkan nama: ").strip()
            teks_nilai = input("Masukkan nilai: ")
            nilai = validasi_nilai(teks_nilai)
            if nilai is None:
                print("Nilai tidak valid")
            else:
                data[nama] = nilai
                print(f"{nama} tersimpan")
        elif pilihan == "2":
            cetak_rekap(data)
        elif pilihan == "3":
            nama = input("Masukkan nama: ").strip()
            if nama in data:
                del data[nama]
                print(f"{nama} dihapus dari data")
            else:
                print(f"{nama} tidak ditemukan")
        elif pilihan == "0":
            print("Keluar dari program.")
            break
        else:
            print("Pilihan tidak valid")


if __name__ == "__main__":
    main()