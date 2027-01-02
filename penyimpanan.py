import os
import json
import csv
def baca_transaksi(name_file="transaksi.json"):
    if (os.path.exists(name_file)):
        with open(name_file,  "r", encoding="utf-8") as file:
            return json.load(file)
    else:
        return []

def simpan_transaksi(transaksi, name_file="transaksi.json"):
    ls = baca_transaksi(name_file) 
    ls.append(transaksi)
    with open(name_file, "w", encoding="utf-8") as file:
        json.dump(ls, file, indent=2)

def ekspor_csv(name_file_json="transaksi.json", name_file_csv="laporan.csv"):
    ls = baca_transaksi(name_file_json)
    with open(name_file_csv, "w", newline="",encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames = [
        "total_produk",
        "total_unit",
        "total_belanja",
        "diskon",
        "nominal_diskon",
        "total_setelah_diskon",
        "nominal_bayar",
        "kembalian", ], extrasaction="ignore" )
        writer.writeheader()
        writer.writerows(ls)

if __name__ == "__main__":
    contoh = {
        "keranjang": [{"nama": "Kopi", "harga": 15000, "jumlah": 2, "subtotal": 30000}],
        "total_produk": 1,
        "total_unit": 2,
        "total_belanja": 30000,
        "diskon": 10,
        "nominal_diskon": 3000,
        "total_setelah_diskon": 27000,
        "nominal_bayar": 30000,
        "kembalian": 3000,
    }
    simpan_transaksi(contoh)
    print("Total riwayat:", len(baca_transaksi()))
    ekspor_csv()
