daftar_harga = [15000, 10000, 15000]
total = 0
print("========== SHOPPING CART ==========")
for i, v  in enumerate(daftar_harga):
    print(f"{i + 1}. Harga Barang: Rp{v}")
    total += v
print("===================================")
print(f"jumlah Barang: {len(daftar_harga)}")
print(f"Total Harga: Rp{total}")
print("===================================")