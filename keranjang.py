from kasir import input_angka, input_nama, hitung_kembalian
from datetime import datetime
keranjang = []

total_produk = 0
total_unit = 0
total_belanja = 0
nominal_bayar = 0
transaksi_dibatalkan = False

def hitung_diskon(total_belanja, diskon):
    nominal_diskon = round(total_belanja * diskon / 100)
    total_setelah_diskon = total_belanja - nominal_diskon
    return nominal_diskon, total_setelah_diskon

def kembalian_uang(nominal_bayar, total_setelah_diskon):
    global kembalian
    kembalian = hitung_kembalian(nominal_bayar, total_setelah_diskon)

def cetak_struk(transaksi):
    keranjang = transaksi["keranjang"]
    total_produk = transaksi["total_produk"]
    total_unit = transaksi["total_unit"]
    total_belanja = transaksi["total_belanja"]
    diskon = transaksi["diskon"]
    nominal_diskon = transaksi["nominal_diskon"]
    total_setelah_diskon = transaksi["total_setelah_diskon"]
    nominal_bayar = transaksi["nominal_bayar"]
    kembalian = transaksi["kembalian"]

    print("="*60)
    print(" "*20 +"SMART CASHIER V4")
    print("="*60)
    if not keranjang:
        print("Keranjang belanja kosong.")
    else:
        print(f"Tanggal: {datetime.now().strftime('%d-%m-%Y')}")
        print(f"Waktu transaksi: {datetime.now().strftime('%H:%M:%S')}")
        print("No. \tNama Barang\tHarga\t\tQty\tSubtotal")
        print("-"*60)
        for nomor, item in enumerate(keranjang, start=1):
            nama_barang = item["nama"]
            harga_barang = item["harga"]
            jumlah_barang = item["jumlah"]
            subtotal = item["subtotal"]
            print(f"{nomor:<7} {nama_barang:<15} Rp{harga_barang:<13,.0f} {jumlah_barang:<7} Rp{subtotal:,.0f}")
        print("-" * 60)
        print(f"Total produk\t: {total_produk}")
        print(f"Total Unit\t: {total_unit}")
        print("-" * 60)
        print(f"Total Belanja\t: Rp{total_belanja:,.0f}")
        print(f"Diskon\t\t: {diskon}%")
        print(f"nominal diskon\t: Rp{nominal_diskon:,.0f}")
        print(f"Total tagihan\t: Rp{total_setelah_diskon:,.0f}")
        print("-" * 60 )
        print(f"Nominal Bayar\t: Rp{nominal_bayar:,.0f}")
        if total_setelah_diskon == 0:
            print("Transaksi gratis")
        elif nominal_bayar == total_setelah_diskon:
            print("Uang Kembali\t: Rp0")
        else:
            print(f"Uang Kembali\t: Rp{abs(kembalian):,.0f}")
        print("=" * 60)
        print("Status \t\t: BERHASIL")
        print("=" * 60)
        print(" "*15 +"Terima kasih telah berbelanja")

while True:
    nama_barang = input_nama("Masukkan nama barang: (ketik selesai untuk berhenti menambahkan barang) ")
    if nama_barang.lower() == "selesai":
        break
    harga_barang = input_angka("Masukkan harga barang: ")
    jumlah_barang = input_angka("Masukkan jumlah barang: ")
    keranjang.append({"nama": nama_barang, "harga": harga_barang, "jumlah": jumlah_barang, "subtotal": 0})
    lanjut = input("Apakah ingin menambahkan barang lagi? (y/n): ").strip().lower()
    while lanjut not in ["y", "n"]:
        print("Pilihan tidak valid! Masukkan y atau n.")
        lanjut = input("Apakah ingin menambahkan barang lagi? (y/n): ").strip().lower()
    if lanjut.strip() == "n":
        break



if not keranjang:
    print("Keranjang belanja kosong.")
else:
    diskon = input_angka("Masukkan diskon (dalam persen): ", minimum=0, maksimum=100)
    
    for nomor, item in enumerate(keranjang, start=1):
            nama_barang = item["nama"]
            harga_barang = item["harga"]
            jumlah_barang = item["jumlah"]
            subtotal = harga_barang * jumlah_barang
            item["subtotal"] = subtotal
            total_produk += 1
            total_unit += jumlah_barang
            total_belanja += subtotal

    nominal_diskon, total_setelah_diskon = hitung_diskon(total_belanja, diskon)
    print(f"total setelah diskon: Rp{total_setelah_diskon}")
    if total_setelah_diskon > 0:
        nominal_bayar = input_angka("Masukkan jumlah uang yang dibayarkan: ")
    kembalian_uang(nominal_bayar, total_setelah_diskon)
    while nominal_bayar < total_setelah_diskon:
        print("=" * 60)
        print("Pembayaran kurang")
        print("=" * 60)
        print(f"Total belanja: Rp{total_setelah_diskon:,.0f}")
        print(f"Nominal bayar: Rp{nominal_bayar:,.0f}")
        print(f"Nominal kekurangan: Rp{abs(kembalian):,.0f}")
        print("1. Tambahkan uang")
        print("2. Input ulang pembayaran")
        print("3. Batalkan transaksi")
        user_input = input_angka("Pilih tindakan 1-3: ",minimum=1, maksimum=3)
        if user_input == 1:
            nominal_bayar += input_angka("Masukkan jumlah uang yang ditambahkan: ")
            kembalian_uang(nominal_bayar, total_setelah_diskon)

        elif user_input == 2:
            nominal_bayar = input_angka("Masukkan jumlah uang yang dibayarkan: ")
            kembalian_uang(nominal_bayar, total_setelah_diskon)

        elif user_input == 3:
            transaksi_dibatalkan = True
            break

    if not transaksi_dibatalkan:
        transaksi = {
            "keranjang": keranjang,
            "total_produk": total_produk,
            "total_unit": total_unit,
            "total_belanja": total_belanja,
            "diskon": diskon,
            "nominal_diskon": nominal_diskon,
            "total_setelah_diskon": total_setelah_diskon,
            "nominal_bayar": nominal_bayar,
            "kembalian": kembalian
        }
        cetak_struk(transaksi)
    else:
        print("=" * 60)
        print("Transaksi dibatalkan")

print("=" * 60)