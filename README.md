# Starter Kit Praktikum 10: Django MVT, Model Relasi & Admin Instan

Repositori **Starter Kit Praktikum 10 Pemrograman Web** (menggabungkan Modul P10 + P11) menyediakan struktur proyek Django (`myproject` + app `blog`) beserta seluruh tampilan HTML & CSS (`templates/` dan `static/`) sehingga mahasiswa fokus mempelajari inti Django tanpa drama error konfigurasi.

## Panduan Cepat Memulai (Langkah 00)
```bash
git clone https://github.com/Faiz-abdurrachman/pertemuan_10_pemweb.git praktikum-p10
cd praktikum-p10
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
code .
python manage.py runserver
```

## 6 Langkah Berurutan di VS Code
1. **Langkah 1 (`myproject/settings.py`)**: Daftarkan `'blog',` ke `INSTALLED_APPS`.
2. **Langkah 2 (`blog/models.py`)**: Buat model `Category` & `Post` (relasi `ForeignKey` + `slug`).
3. **Langkah 3 (Terminal)**: Jalankan `python manage.py makemigrations` lalu `python manage.py migrate`.
4. **Langkah 4 (`blog/admin.py`)**: Daftarkan custom `CategoryAdmin` & `PostAdmin` + ubah header admin -> coba isi kategori & artikel di `/admin/`.
5. **Langkah 5 (`blog/views.py`)**: Tulis view `post_list`, `post_detail`, dan `about` memakai Django ORM (`filter`, `icontains`, `order_by`, `count`, `get_object_or_404`).
6. **Langkah 6 (`blog/urls.py` & `myproject/urls.py`)**: Sambungkan route URL -> buka `http://127.0.0.1:8000/`.
