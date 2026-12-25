"""Cek hasil latihan lokal. Jalankan hanya dengan latihan.py milik sendiri."""
from pathlib import Path
from contextlib import redirect_stdout
import io, runpy
out = io.StringIO()
with redirect_stdout(out):
    data = runpy.run_path(str(Path(__file__).with_name('latihan.py')))
for name in ('harga', 'jumlah', 'total'):
    if type(data.get(name)) is not int:
        raise SystemExit(f'Periksa {name}: gunakan bilangan bulat, tanpa tanda kutip.')
if data['total'] != data['harga'] * data['jumlah']:
    raise SystemExit('Periksa lagi hubungan harga satuan, jumlah, dan total.')
if out.getvalue().strip() != str(data['total']):
    raise SystemExit('Cetak angka total saja, tanpa label atau pemisah ribuan.')
print('Lulus untuk input ini. Ubah jumlah dan coba lagi tanpa mengedit baris total.')
