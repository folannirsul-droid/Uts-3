from Folan import hitung_total, hitung_pajak

def jalankan_program():
    data = input("Masukkan Daftar Harga Barang yang dibeli: ")
    
    daftar_harga = list(map(int, data.split()))
    
    total = hitung_total(daftar_harga)
    pajak = hitung_pajak(total)
    total_akhir = total + pajak

    print("Total Pembayaran:", total)
    print("Pajak:", pajak)
    print("Total Pembayaran Setelah Pajak:", total_akhir)

jalankan_program()

