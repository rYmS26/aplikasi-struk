"""
Simple Receipt (Struk) Generator
File: receipt_generator.py
Deskripsi: Aplikasi Python sederhana untuk membuat struk (receipt) yang
- menerima input item (nama, qty, harga)
- menghitung subtotal, pajak (opsional), diskon (opsional)
- menampilkan struk di layar
- menyimpan struk ke file .txt

Cara pakai:
$ python receipt_generator.py

Dependencies:
- Python 3.7+

Author: Royhan Ms (contoh)
"""
from datetime import datetime
import textwrap


def currency(n):
    # fungsi untuk mengubah angka ke format rupiah
    """Format angka ke rupiah sederhana."""
    try:
        n = float(n)
    except Exception:
        n = 0.0
    return f"Rp {n:,.0f}".replace(',', '.')


class Receipt:
    # fungsi untuk membuat struk
    def __init__(self, store_name="Toko Contoh", address="", phone=""):
        self.store_name = store_name
        self.address = address
        self.phone = phone
        self.items = []  # list of dicts: {name, qty, price}
        self.discount = 0.0  # as absolute value
        self.tax_rate = 13.0  # percent tetap (fixed) 13%
        self.notes = ""

    def add_item(self, name, qty, price):
        # fungsi untuk menambah item ke struk
        self.items.append({
            'name': name,
            'qty': int(qty),
            'price': float(price),
            'total': int(qty) * float(price),
        })

    def subtotal(self):
        # fungsi untuk menghitung subtotal
        return sum(item['total'] for item in self.items)

    def tax_amount(self):
        # fungsi untuk menghitung pajak
        return round(self.subtotal() * (self.tax_rate / 100.0))

    def total(self):
        # fungsi untuk menghitung total akhir
        return int(self.subtotal() + self.tax_amount() - self.discount)

    def render_text(self, width=40):
        # fungsi untuk merender struk ke format teks
        lines = []
        lines.append(self.store_name.center(width))
        if self.address:
            lines.append(self.address.center(width))
        if self.phone:
            lines.append(self.phone.center(width))
        lines.append("-")
        lines.append(f"Tanggal: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("-")
        lines.append(f"{'Item':20}{'Qty':>5}{'Harga':>8}{'Total':>8}")
        lines.append('-' * width)
        for it in self.items:
            name = it['name']
            if len(name) > 20:
                name = name[:17] + '...'
            lines.append(f"{name:20}{it['qty']:>5}{currency(it['price']):>8}{currency(it['total']):>8}")
        lines.append('-' * width)
        lines.append(f"{'Subtotal':>30}{currency(self.subtotal()):>10}")
        if self.discount:
            lines.append(f"{'Diskon':>30}{currency(self.discount):>10}")
        if self.tax_rate:
            lines.append(f"{f'Pajak ({self.tax_rate}% )':>30}{currency(self.tax_amount()):>10}")
        lines.append(f"{'TOTAL':>30}{currency(self.total()):>10}")
        lines.append('-' * width)
        if self.notes:
            wrapped = textwrap.wrap(self.notes, width)
            lines.extend(wrapped)
        lines.append('\nTerima kasih atas kunjungan Anda!')
        return '\n'.join(lines)

    def save_txt(self, filename=None):
        if not filename:
            filename = f"receipt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(self.render_text())
        return filename


def demo_mode():
    # fungsi demo untuk menampilkan contoh struk
    r = Receipt(store_name='Toko Mahasiswa', address='Jalan Contoh No.1', phone='0812-3456-7890')
    r.add_item('Buku Tulis A4', 2, 15000)
    r.add_item('Pulpen', 3, 5000)
    r.tax_rate = 13  # pajak tetap 13%
    r.discount = 5000
    r.notes = 'Barang yang sudah dibeli tidak dapat dikembalikan.'
    print(r.render_text())
    try:
        fn = r.save_txt()
        print('\nStruk disimpan ke', fn)
    except Exception as e:
        print('Gagal menyimpan txt:', e)


def interactive_mode():
    # fungsi interaktif untuk memasukkan data struk
    print('=== Simple Receipt Generator ===')
    store = input('Nama toko (enter untuk default): ').strip() or 'Toko Saya'
    address = input('Alamat (opsional): ').strip()
    phone = input('Telepon (opsional): ').strip()
    r = Receipt(store, address, phone)
    print('\nMasukkan item. Ketik kosong pada nama untuk selesai.')
    while True:
        name = input('Nama item: ').strip()
        if not name:
            break
        try:
            qty = int(input('Jumlah: '))
        except Exception:
            print('Jumlah harus angka, ulangi. (default 1)')
            qty = 1
        try:
            price = float(input('Harga satuan: '))
        except Exception:
            print('Harga harus angka, ulangi. (default 0)')
            price = 0.0
        r.add_item(name, qty, price)
    # Pajak tidak lagi diminta dari user; ditetapkan tetap 13%
    r.tax_rate = 13.0
    try:
        disc = input('Diskon (nilai rupiah, enter=0): ').strip()
        r.discount = float(disc) if disc else 0.0
    except Exception:
        r.discount = 0.0
    notes = input('Catatan (opsional): ').strip()
    r.notes = notes

    print('\n--- Struk ---')
    print(r.render_text())

    save = input('\nSimpan struk ke file? (y/n): ').strip().lower()
    if save == 'y':
        fn = r.save_txt()
        print('Disimpan sebagai', fn)
    print('\nSelesai.')


if __name__ == '__main__':
    print('Pilih mode:')
    print('1) Demo (contoh struk)')
    print('2) Interaktif (masukkan data sendiri)')
    mode = input('Mode (1/2): ').strip()
    if mode == '1':
        demo_mode()
    else:
        interactive_mode()
