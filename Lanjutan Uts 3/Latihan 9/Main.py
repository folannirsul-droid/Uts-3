from folan import ubah_ke_list, hitung_rata_rata

jumlah_mahasiswa = int(input("Masukkan Jumlah Mahasiswa : "))

for i in range(1, jumlah_mahasiswa + 1):
    input_nilai = input(f"Masukkan Nilai Mahasiswa {i}: ")
    nilai_mahasiswa = ubah_ke_list(input_nilai)

    rata_rata = hitung_rata_rata(nilai_mahasiswa)
    print(f"Rata-rata nilai mahasiswa {i} : {rata_rata}")
