def input_angka(pesan, minimum=1, maksimum=None):
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < minimum:
                print(f"Nilai harus lebih dari atau sama dengan {minimum}.")
                continue
            if maksimum is not None and nilai > maksimum:
                print(f"Nilai harus kurang dari atau sama dengan {maksimum}.")
                continue
            return nilai
        except ValueError:
            print("Input harus berupa angka.")


def input_nama(pesan):
    while True:
        nama = input(pesan).strip()
        if not nama:
            print("Nama tidak boleh kosong.")
            continue
        return nama


def hitung_transaksi(harga, jumlah, diskon):
    subtotal = harga * jumlah
    nominal_diskon = subtotal * diskon / 100
    total = subtotal - nominal_diskon
    return subtotal, nominal_diskon, total


def hitung_kembalian(uang_bayar, total):
    return uang_bayar - total


def cetak_struk(
    nama_barang,
    harga_barang,
    jumlah_barang,
    diskon,
    uang_bayar,
    subtotal,
    nominal_diskon,
    total,
    kembalian,
):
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
        print("status: gagal")
    else:
        print(f"Uang kembali: Rp{kembalian:.2f}")
        print("status: berhasil")


def main():
    nama_barang = input_nama("Masukkan nama barang: ")
    harga_barang = input_angka("Masukkan harga barang: ")
    jumlah_barang = input_angka("Masukkan jumlah barang: ")
    diskon = input_angka("Masukkan diskon (dalam persen): ", minimum=0, maksimum=100)
    uang_bayar = 0
    if diskon != 100:
        uang_bayar = input_angka("Masukkan jumlah uang yang dibayarkan: ")

    subtotal, nominal_diskon, total = hitung_transaksi(
        harga_barang, jumlah_barang, diskon
    )
    kembalian = hitung_kembalian(uang_bayar, total)
    cetak_struk(
        nama_barang,
        harga_barang,
        jumlah_barang,
        diskon,
        uang_bayar,
        subtotal,
        nominal_diskon,
        total,
        kembalian,
    )


if __name__ == "__main__":
    main()
