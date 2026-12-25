# Dua minuman, harga dalam rupiah. Gunakan angka fiktif saja.
harga = 15000
jumlah = 5
diskon = 10
uang_bayar = 100000
# TODO 1: Ganti None dengan ekspresi yang menghitung seluruh biaya.
harga_setelah_diskon = harga - (harga * diskon / 100)
total = harga_setelah_diskon * jumlah
uang_kembali = uang_bayar - total

# TODO 2: Tampilkan hanya angka total di terminal.
print(int(total))
print(int(uang_kembali))
