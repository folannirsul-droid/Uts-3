def format_rupiah(angka):
    teks = str(angka)
    hasil = ""
    hitung = 0

    for i in range(len(teks) - 1, -1, -1):
        hasil = teks[i] + hasil
        hitung += 1

        if hitung % 3 == 0 and i != 0:
            hasil = "." + hasil

    return "Rp. " + hasil
