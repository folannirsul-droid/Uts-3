def ubah_ke_list(teks_nilai):
    return list(map(int, teks_nilai.split()))

def hitung_rata_rata(daftar_nilai):
    return sum(daftar_nilai) / len(daftar_nilai)
