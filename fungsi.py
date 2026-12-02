from database import koneksi, perintah


# Mengambil Data Ayam
def ambil_data():
    perintah.execute("SELECT * FROM ayam")
    return perintah.fetchall()


# Menambah Data Ayam
def tambah_data(jenis, umur, kesehatan, vaksinasi):
    perintah.execute(
        "INSERT INTO ayam (jenis, umur, kesehatan, vaksinasi) VALUES (?, ?, ?, ?)",
        (jenis, umur, kesehatan, vaksinasi)
    )
    koneksi.commit()


# Mengubah Data Ayam
def ubah_data(id_ayam, jenis, umur, kesehatan, vaksinasi):
    perintah.execute(
        "UPDATE ayam SET jenis=?, umur=?, kesehatan=?, vaksinasi=? WHERE id=?",
        (jenis, umur, kesehatan, vaksinasi, id_ayam)
    )
    koneksi.commit()


# Menghapus Data Ayam
def hapus_data(id_ayam):
    perintah.execute("DELETE FROM ayam WHERE id=?", (id_ayam,))
    koneksi.commit()


# Menghitung Data Ayam
def hitung_data(kondisi=""):
    perintah.execute("SELECT COUNT(*) FROM ayam " + kondisi)
    return perintah.fetchone()[0]