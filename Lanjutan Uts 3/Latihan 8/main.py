from folan import ubah_ke_list, hitung_total

jumlah_konsumen = int(input("Masukkan Jumlah Konsumen: "))
print()

for i in range(1, jumlah_konsumen + 1):
    data_input = input(
        f"Masukkan Harga Barang yang dibeli Konsumen {i}: "
    )
    daftar_harga = ubah_ke_list(data_input)
    total = hitung_total(daftar_harga)

    print(f"\nTotal Pembayaran Konsumen {i}: {total}\n")
