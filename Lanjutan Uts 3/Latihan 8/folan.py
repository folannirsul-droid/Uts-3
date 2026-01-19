def ubah_ke_list(teks_harga):
    return list(map(int, teks_harga.split()))

def hitung_total(harga_barang):
    return sum(harga_barang)
