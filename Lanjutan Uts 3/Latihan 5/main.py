from Folan import format_rupiah

def jalankan_program():
    masukan = input("Masukkan angka: ")
    angka = int(masukan)

    rupiah = format_rupiah(angka)

    print(rupiah)

jalankan_program()
