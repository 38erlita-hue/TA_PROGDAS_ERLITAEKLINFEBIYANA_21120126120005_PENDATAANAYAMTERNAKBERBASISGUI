import sqlite3

# Koneksi Database
koneksi = sqlite3.connect("data_ayam.db")
perintah = koneksi.cursor()

# Membuat Tabel Ayam
perintah.execute("""
    CREATE TABLE IF NOT EXISTS ayam (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        jenis TEXT,
        umur INTEGER,
        kesehatan TEXT,
        vaksinasi TEXT
    )
""")

koneksi.commit()