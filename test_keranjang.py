import pytest

from keranjang_v4 import (
    cetak_struk,
    hitung_diskon,
    hitung_keranjang,
    input_keranjang,
    main,
    proses_pembayaran,
)


@pytest.mark.parametrize(
    "total_belanja, diskon, expected",
    [
        (85000, 10, (8500, 76500)),
        (85000, 0, (0, 85000)),
        (85000, 100, (85000, 0)),
        (10009, 10, (1001, 9008)),
        (0, 10, (0, 0)),
        (50000, 20, (10000, 40000)),
    ],
    ids=[
        "diskon-normal",
        "diskon-nol",
        "diskon-penuh",
        "diskon-pembulatan",
        "edge-case-1",
        "edge-case-2",
    ],
)
def test_hitung_diskon(total_belanja, diskon, expected):
    assert hitung_diskon(total_belanja, diskon) == expected


@pytest.mark.parametrize(
    "keranjang, expected",
    [
        ([], (0, 0, 0)),
        ([{"nama": "Kopi", "harga": 15000, "jumlah": 2}], (1, 2, 30000)),
        (
            [
                {"nama": "Kopi", "harga": 15000, "jumlah": 2},
                {"nama": "Susu", "harga": 10000, "jumlah": 1},
                {"nama": "Gula", "harga": 15000, "jumlah": 3},
            ],
            (3, 6, 85000),
        ),
    ],
    ids=["keranjang-kosong", "satu-produk", "banyak-produk"],
)
def test_hitung_keranjang(keranjang, expected):
    assert hitung_keranjang(keranjang) == expected


def test_subtotal_produk():
    keranjang = [{"nama": "Kopi", "harga": 15000, "jumlah": 2}]

    hitung_keranjang(keranjang)

    assert keranjang[0]["subtotal"] == 30000


@pytest.mark.parametrize(
    "total_tagihan, daftar_input, expected",
    [
        (
            76500,
            ["100000"],
            {"status": "berhasil", "nominal_bayar": 100000, "kembalian": 23500},
        ),
        (
            76500,
            ["76500"],
            {"status": "berhasil", "nominal_bayar": 76500, "kembalian": 0},
        ),
        (0, ["0"], {"status": "berhasil", "nominal_bayar": 0, "kembalian": 0}),
        (
            76500,
            ["70000", "1", "10000"],
            {"status": "berhasil", "nominal_bayar": 80000, "kembalian": 3500},
        ),
        (
            76500,
            ["70000", "2", "100000"],
            {"status": "berhasil", "nominal_bayar": 100000, "kembalian": 23500},
        ),
        (
            76500,
            ["70000", "3"],
            {"status": "dibatalkan", "nominal_bayar": 0, "kembalian": 0},
        ),
        (
            76500,
            ["70000", "1", "1000", "1", "5500"],
            {"status": "berhasil", "nominal_bayar": 76500, "kembalian": 0},
        ),
    ],
    ids=[
        "pembayaran-lebih",
        "pembayaran-pas",
        "transaksi-gratis",
        "tambah-bayar",
        "Input-ulang-pembayaran",
        "transaksi-dibatalkan",
        "percobaan-pembayaran-berkali-kali",
    ],
)
def test_proses_pembayaran(monkeypatch, total_tagihan, daftar_input, expected):
    daftar_input = iter(daftar_input)
    monkeypatch.setattr("builtins.input", lambda pesan: next(daftar_input))

    hasil = proses_pembayaran(total_tagihan)

    assert hasil == expected


@pytest.mark.parametrize(
    "daftar_input, expected",
    [
        (["selesai"], []),
        (
            ["Kopi", "15000", "2", "n"],
            [{"nama": "Kopi", "harga": 15000, "jumlah": 2, "subtotal": 0}],
        ),
        (
            ["Kopi", "15000", "2", "y", "Susu", "10000", "1", "n"],
            [
                {"nama": "Kopi", "harga": 15000, "jumlah": 2, "subtotal": 0},
                {"nama": "Susu", "harga": 10000, "jumlah": 1, "subtotal": 0},
            ],
        ),
        (
            ["Kopi", "15000", "2", "xyz", "n"],
            [{"nama": "Kopi", "harga": 15000, "jumlah": 2, "subtotal": 0}],
        ),
        (
            ["Kopi", "15000", "2", " Y ", "Susu", "10000", "1", "N"],
            [
                {"nama": "Kopi", "harga": 15000, "jumlah": 2, "subtotal": 0},
                {"nama": "Susu", "harga": 10000, "jumlah": 1, "subtotal": 0},
            ],
        ),
        (
            ["Kopi", "15000", "2", "y", "SELESAI"],
            [{"nama": "Kopi", "harga": 15000, "jumlah": 2, "subtotal": 0}],
        ),
    ],
    ids=[
        "keranjang-kosong",
        "satu-produk",
        "multiple-product",
        "invalid-continuation-input",
        "case-insensitive",
        "sentinel-setelah-memasukkan-produk",
    ],
)
def test_input_keranjang(monkeypatch, daftar_input, expected):
    jawaban = iter(daftar_input)
    monkeypatch.setattr("builtins.input", lambda pesan: next(jawaban))

    assert input_keranjang() == expected


@pytest.mark.parametrize(
    "transaksi, expected_output, unexpected_output",
    [
        (
            {
                "keranjang": [
                    {"nama": "Kopi", "harga": 15000, "jumlah": 2, "subtotal": 30000}
                ],
                "total_produk": 1,
                "total_unit": 2,
                "total_belanja": 30000,
                "diskon": 10,
                "nominal_diskon": 3000,
                "total_setelah_diskon": 27000,
                "nominal_bayar": 30000,
                "kembalian": 3000,
            },
            [
                "SMART CASHIER V4",
                "Kopi",
                "Total Belanja\t: Rp30,000",
                "Total tagihan\t: Rp27,000",
                "Uang Kembali\t: Rp3,000",
                "BERHASIL",
                "Terima kasih telah berbelanja",
            ],
            [],
        ),
        (
            {
                "keranjang": [],
                "total_produk": 0,
                "total_unit": 0,
                "total_belanja": 0,
                "diskon": 0,
                "nominal_diskon": 0,
                "total_setelah_diskon": 0,
                "nominal_bayar": 0,
                "kembalian": 0,
            },
            ["SMART CASHIER V4", "Keranjang belanja kosong."],
            ["BERHASIL", "Terima kasih telah berbelanja"],
        ),
        (
            {
                "keranjang": [
                    {"nama": "Kopi", "harga": 15000, "jumlah": 2, "subtotal": 30000}
                ],
                "total_produk": 1,
                "total_unit": 2,
                "total_belanja": 30000,
                "diskon": 100,
                "nominal_diskon": 30000,
                "total_setelah_diskon": 0,
                "nominal_bayar": 0,
                "kembalian": 0,
            },
            [
                "Kopi",
                "Diskon\t\t: 100%",
                "Total tagihan\t: Rp0",
                "Transaksi gratis",
                "BERHASIL",
            ],
            ["Uang Kembali"],
        ),
        (
            {
                "keranjang": [
                    {"nama": "Kopi", "harga": 15000, "jumlah": 2, "subtotal": 30000}
                ],
                "total_produk": 1,
                "total_unit": 2,
                "total_belanja": 30000,
                "diskon": 0,
                "nominal_diskon": 0,
                "total_setelah_diskon": 30000,
                "nominal_bayar": 30000,
                "kembalian": 0,
            },
            ["Kopi", "Total tagihan\t: Rp30,000", "Uang Kembali\t: Rp0", "BERHASIL"],
            ["Transaksi gratis"],
        ),
    ],
    ids=["transaksi-normal", "keranjang-kosong", "transaksi-gratis", "pembayaran-pas"],
)
def test_cetak_struk(capsys, transaksi, expected_output, unexpected_output):

    # Act
    cetak_struk(transaksi)

    hasil = capsys.readouterr()

    # Assert
    for teks in expected_output:
        assert teks in hasil.out
    for teks in unexpected_output:
        assert teks not in hasil.out


@pytest.mark.parametrize(
    "daftar_input, expected_output, unexpected_output",
    [
        (
            ["Kopi", "15000", "2", "n", "10", "30000"],
            ["Kopi", "Total tagihan : Rp27,000", "Uang Kembali : Rp3,000", "BERHASIL"],
            ["Transaksi dibatalkan"],
        ),
        (
            ["selesai"],
            ["Keranjang belanja kosong."],
            ["SMART CASHIER V4", "BERHASIL", "Transaksi dibatalkan"],
        ),
        (
            ["Kopi", "15000", "2", "n", "0", "10000", "3"],
            ["Pembayaran kurang", "Transaksi dibatalkan"],
            ["SMART CASHIER V4", "BERHASIL", "Terima kasih telah berbelanja"],
        ),
        (
            ["Kopi", "15000", "2", "n", "100"],
            [
                "Kopi",
                "Diskon : 100%",
                "Total tagihan : Rp0",
                "Transaksi gratis",
                "BERHASIL",
            ],
            ["Uang Kembali", "Transaksi dibatalkan"],
        ),
        (
            [
                "Kopi",
                "15000",
                "2",
                "y",
                "Susu",
                "10000",
                "1",
                "n",
                "10",
                "30000",
                "1",
                "10000",
            ],
            [
                "SMART CASHIER V4",
                "BERHASIL",
                "Total produk : 2",
                "Total Unit : 3",
                "Total Belanja : Rp40,000",
                "nominal diskon : Rp4,000",
                "Total tagihan : Rp36,000",
                "Nominal Bayar : Rp40,000",
                "Uang Kembali : Rp4,000",
            ],
            ["Transaksi dibatalkan"],
        ),
    ],
    ids=[
        "Normal",
        "keranjang-kosong",
        "transaksi-dibatalkan",
        "transaksi-gratis",
        "multiple-product-dan-tambahan-pembayaran",
    ],
)
def test_main(monkeypatch, capsys, daftar_input, expected_output, unexpected_output):
    # Arrange
    jawaban = iter(daftar_input)

    monkeypatch.setattr("builtins.input", lambda pesan: next(jawaban))

    main()

    hasil = capsys.readouterr()
    output = " ".join(hasil.out.split())

    for teks in expected_output:
        assert teks in output

    for teks in unexpected_output:
        assert teks not in output
