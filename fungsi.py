def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return None
    return a / b


print(tambah(10, 5))
print(kurang(10, 5))
print(kali(10, 5))
print(bagi(10, 5))
print(bagi(10, 0))

hasil = kali(tambah(10, 5), kurang(8, 3))

print(hasil)
