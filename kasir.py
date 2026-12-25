while True:
    nama_barang = input("Masukkan nama barang: ").strip()
    if not nama_barang:
        print("Nama barang tidak boleh kosong.")
        continue
    break
while True:
    try:
        harga_barang = int(input("Masukkan harga barang: "))
        if harga_barang <= 0:
            print("Harga barang harus lebih dari 0.")
            continue
        break
    except ValueError:
        print("Harga barang harus berupa angka.")
while True:
    try:
        jumlah_barang = int(input("Masukkan jumlah barang: "))
        if jumlah_barang <= 0:
            print("Jumlah barang harus lebih dari 0.")
            continue
        break
    except ValueError:
        print("Jumlah barang harus berupa angka.")
while True:
    try:
        diskon = int(input("Masukkan diskon (dalam persen): "))
        if diskon < 0 or diskon > 100:
            print("Diskon harus antara 0 dan 100.")
            continue
        break
    except ValueError:
        print("Diskon harus berupa angka.")
uang_bayar = 0
while diskon != 100:
    try:
        uang_bayar = int(input("Masukkan jumlah uang yang dibayarkan: "))
        if uang_bayar <= 0:
            print("Jumlah uang yang dibayarkan harus lebih dari 0.")
            continue
        break
    except ValueError:
        print("Jumlah uang yang dibayarkan harus berupa angka.")

subtotal = harga_barang * jumlah_barang
nominal_diskon = subtotal * diskon / 100
total = subtotal - nominal_diskon
if uang_bayar < total and diskon != 100:
    print("Uang yang dibayarkan tidak cukup.")
elif uang_bayar == total and total > 0:
    print("Uang yang dibayarkan pas.")
kembalian = uang_bayar - total
print("===============================")
print(f"Nama barang: {nama_barang}")
print(f"Harga barang: Rp{harga_barang:.2f}")
print(f"Jumlah barang: {jumlah_barang}")
print(f"Diskon: {diskon}%")
print(f"Uang bayar: Rp{uang_bayar:.2f}")
print("=========== STRUK ===============")
print(f"Nama barang: {nama_barang}")
print(f"subtotal: Rp{subtotal:.2f}")
print(f"diskon harga: Rp{nominal_diskon:.2f}")
print(f"Total harga: Rp{total:.2f}")
print(f"Uang bayar: Rp{uang_bayar:.2f}")
if total == 0:
    print("transaksi gratis")
    print("status: berhasil")
elif uang_bayar < total:
    print(f"Nominal kekurangan: Rp{abs(kembalian):.2f}")
    print("Uang yang dibayarkan tidak cukup.")
    print("status: gagal")
else:
    print(f"Uang kembali: Rp{kembalian:.2f}")
    print("status: berhasil")