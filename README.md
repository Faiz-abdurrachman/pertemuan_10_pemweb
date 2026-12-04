# Solusi Referensi Praktikum 10: Django MVT, Model Relasi & Admin Instan

Repositori solusi lengkap **Pertemuan 10 Pemrograman Web** (gabungan ringkas Modul P10 & P11: Struktur MVT, Model `Category` & `Post`, Migrasi SQLite, Custom Django Admin, dan Django ORM Views).

## Cara Menjalankan
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Buka `http://127.0.0.1:8000/` untuk melihat blog dan `http://127.0.0.1:8000/admin/` untuk masuk ke Panel Admin Blog Kampus.
