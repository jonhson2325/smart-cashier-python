"""Program kasir untuk mengelola keranjang, diskon, pembayaran, dan struk."""

from datetime import datetime

from kasir import hitung_kembalian, input_angka, input_nama
from penyimpanan import ekspor_csv, simpan_transaksi

def hitung_diskon(total_belanja: int, diskon: int) -> tuple[int, int]:
    """Hitung nominal diskon dan total belanja setelah diskon."""
    nominal_diskon = round(total_belanja * diskon / 100)
    total_setelah_diskon = total_belanja - nominal_diskon
    return nominal_diskon, total_setelah_diskon


def proses_pembayaran(total_tagihan: int) -> dict[str, str | int]:
    """Memproses pembayaran hingga lunas atau transaksi dibatalkan."""

    informasi = {"status": "berhasil", "nominal_bayar": 0, "kembalian": 0}

    if total_tagihan == 0:
        return informasi

    if total_tagihan > 0:
        informasi["nominal_bayar"] = input_angka(
            "Masukkan jumlah uang yang dibayarkan: "
        )
    informasi["kembalian"] = hitung_kembalian(informasi["nominal_bayar"], total_tagihan)

    while informasi["nominal_bayar"] < total_tagihan:
        print("=" * 60)
        print("Pembayaran kurang")
        print("=" * 60)
        print(f"Total belanja: Rp{total_tagihan:,.0f}")
        print(f"Nominal bayar: Rp{informasi['nominal_bayar']:,.0f}")
        print(f"Nominal kekurangan: Rp{abs(informasi['kembalian']):,.0f}")
        print("1. Tambahkan uang")
        print("2. Input ulang pembayaran")
        print("3. Batalkan transaksi")
        user_input = input_angka("Pilih tindakan 1-3: ", minimum=1, maksimum=3)
        if user_input == 1:
            informasi["nominal_bayar"] += input_angka(
                "Masukkan jumlah uang yang ditambahkan: "
            )
            informasi["kembalian"] = hitung_kembalian(
                informasi["nominal_bayar"], total_tagihan
            )

        elif user_input == 2:
            informasi["nominal_bayar"] = input_angka(
                "Masukkan jumlah uang yang dibayarkan: "
            )
            informasi["kembalian"] = hitung_kembalian(
                informasi["nominal_bayar"], total_tagihan
            )

        elif user_input == 3:
            informasi["status"] = "dibatalkan"
            informasi["kembalian"] = 0
            informasi["nominal_bayar"] = 0
            return informasi

    return informasi


def cetak_struk(transaksi: dict[str, list[dict] | int]) -> None:
    """Cetak ringkasan transaksi dan struk belanja."""
    keranjang = transaksi["keranjang"]
    total_produk = transaksi["total_produk"]
    total_unit = transaksi["total_unit"]
    total_belanja = transaksi["total_belanja"]
    diskon = transaksi["diskon"]
    nominal_diskon = transaksi["nominal_diskon"]
    total_setelah_diskon = transaksi["total_setelah_diskon"]
    nominal_bayar = transaksi["nominal_bayar"]
    kembalian = transaksi["kembalian"]
    sekarang = datetime.now()

    print("=" * 60)
    print(" " * 20 + "SMART CASHIER V4")
    print("=" * 60)
    if not keranjang:
        print("Keranjang belanja kosong.")
    else:
        print(f"Tanggal: {sekarang.strftime('%d-%m-%Y')}")
        print(f"Waktu transaksi: {sekarang.strftime('%H:%M:%S')}")
        print("No. \tNama Barang\tHarga\t\tQty\tSubtotal")
        print("-" * 60)
        for nomor, item in enumerate(keranjang, start=1):
            nama_barang = item["nama"]
            harga_barang = item["harga"]
            jumlah_barang = item["jumlah"]
            subtotal = item["subtotal"]
            print(
                f"{nomor:<7} {nama_barang:<15} Rp{harga_barang:<13,.0f} {jumlah_barang:<7} Rp{subtotal:,.0f}"
            )
        print("-" * 60)
        print(f"Total produk\t: {total_produk}")
        print(f"Total Unit\t: {total_unit}")
        print("-" * 60)
        print(f"Total Belanja\t: Rp{total_belanja:,.0f}")
        print(f"Diskon\t\t: {diskon}%")
        print(f"nominal diskon\t: Rp{nominal_diskon:,.0f}")
        print(f"Total tagihan\t: Rp{total_setelah_diskon:,.0f}")
        print("-" * 60)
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
        print(" " * 15 + "Terima kasih telah berbelanja")


def input_keranjang() -> list[dict[str, str | int]]:
    """Minta pengguna memasukkan barang beserta harga dan jumlahnya."""
    keranjang = []

    while True:
        nama_barang = input_nama(
            "Masukkan nama barang: (ketik selesai untuk berhenti menambahkan barang) "
        )
        if nama_barang.lower() == "selesai":
            break
        harga_barang = input_angka("Masukkan harga barang: ")
        jumlah_barang = input_angka("Masukkan jumlah barang: ")
        keranjang.append(
            {
                "nama": nama_barang,
                "harga": harga_barang,
                "jumlah": jumlah_barang,
                "subtotal": 0,
            }
        )
        lanjut = input("Apakah ingin menambahkan barang lagi? (y/n): ").strip().lower()
        while lanjut not in ["y", "n"]:
            print("Pilihan tidak valid! Masukkan y atau n.")
            lanjut = (
                input("Apakah ingin menambahkan barang lagi? (y/n): ").strip().lower()
            )
        if lanjut == "n":
            break

    return keranjang


def hitung_keranjang(keranjang: list[dict[str, str | int]]) -> tuple[int, int, int]:
    """Hitung ringkasan keranjang dan perbarui subtotal setiap item."""
    total_produk = 0
    total_unit = 0
    total_belanja = 0
    for item in keranjang:
        harga_barang = item["harga"]
        jumlah_barang = item["jumlah"]
        subtotal = harga_barang * jumlah_barang
        item["subtotal"] = subtotal
        total_produk += 1
        total_unit += jumlah_barang
        total_belanja += subtotal
    return total_produk, total_unit, total_belanja


def main() -> None:
    """Jalankan alur utama aplikasi kasir."""

    keranjang = input_keranjang()

    if not keranjang:
        print("Keranjang belanja kosong.")
        print("=" * 60)
        return

    diskon = input_angka("Masukkan diskon (dalam persen): ", minimum=0, maksimum=100)

    total_produk, total_unit, total_belanja = hitung_keranjang(keranjang)

    nominal_diskon, total_setelah_diskon = hitung_diskon(total_belanja, diskon)

    print(f"total setelah diskon: Rp{total_setelah_diskon}")

    informasi = proses_pembayaran(total_setelah_diskon)

    if informasi["status"] != "berhasil":
        print("=" * 60)
        print("Transaksi dibatalkan")
        print("=" * 60)
        return
    transaksi = {
        "keranjang": keranjang,
        "total_produk": total_produk,
        "total_unit": total_unit,
        "total_belanja": total_belanja,
        "diskon": diskon,
        "nominal_diskon": nominal_diskon,
        "total_setelah_diskon": total_setelah_diskon,
        "nominal_bayar": informasi["nominal_bayar"],
        "kembalian": informasi["kembalian"],
    }

    cetak_struk(transaksi)
    simpan_transaksi(transaksi)
    ekspor_csv()
    print("=" * 60)


if __name__ == "__main__":
    main()
