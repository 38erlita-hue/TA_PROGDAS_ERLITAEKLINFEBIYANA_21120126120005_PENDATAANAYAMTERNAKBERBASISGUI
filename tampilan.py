import tkinter as tk
from tkinter import ttk, messagebox
from fungsi import (
    ambil_data, tambah_data, ubah_data,
    hapus_data, hitung_data
)


# Class Aplikasi
class AplikasiAyam:

    def __init__(self, jendela):
        self.jendela = jendela
        self.jendela.title("Pendataan Ayam Ternak")
        self.jendela.geometry("950x600")
        self.jendela.configure(background="#F7EFF2")

        self.buat_tampilan()
        self.dashboard()


# Tampilan Utama
    def buat_tampilan(self):
        self.menu = tk.Frame(
            self.jendela, background="#B97891", width=190
        )
        self.menu.pack(side="left", fill="y")
        self.menu.pack_propagate(False)

        tk.Label( 
            self.menu, text="PENDATAAN\nAYAM TERNAK",
            background="#B97891", foreground="white",
            font=("Arial", 15, "bold")
        ).pack(pady=30)

        daftar_menu = [
            ("Dashboard", self.dashboard),
            ("Data Ayam", self.data_ayam),
            ("Tambah Data", self.tambah),
            ("Tentang Aplikasi", self.tentang)
        ]

        for nama, perintah in daftar_menu:
            tk.Button(
                self.menu, text=nama, command=perintah,
                background="#B97891", foreground="white",
                relief="flat"
            ).pack(fill="x", padx=10, pady=8)

        self.konten = tk.Frame(
            self.jendela, background="#F7EFF2"
        )
        self.konten.pack(
            side="right", fill="both", expand=True,
            padx=20, pady=20
        )


# Mengatur Halaman
    def bersihkan(self):
        for bagian in self.konten.winfo_children():
            bagian.destroy()

    def judul(self, tulisan):
        tk.Label(
            self.konten, text=tulisan,
            background="#F7EFF2", foreground="#96566F",
            font=("Arial", 20, "bold")
        ).pack(anchor="w", pady=15)


# Dashboard
    def dashboard(self):
        self.bersihkan()
        self.judul("Dashboard")

        ringkasan = [
            ("Total Ayam", ""),
            ("Ayam Petelur", "WHERE jenis='Ayam Petelur'"),
            ("Ayam Broiler", "WHERE jenis='Ayam Broiler'"),
            ("Ayam Sehat", "WHERE kesehatan='Sehat'"),
            ("Ayam Tidak Sehat", "WHERE kesehatan='Tidak Sehat'"),
            ("Belum Vaksin", "WHERE vaksinasi='Belum'")
        ]

        for nama, kondisi in ringkasan:
            jumlah = hitung_data(kondisi)

            tk.Label(
                self.konten, text=f"{nama}: {jumlah}",
                background="white", foreground="#96566F",
                font=("Arial", 13, "bold"),
                padx=20, pady=12
            ).pack(fill="x", pady=5)


# Data Ayam
    def data_ayam(self):
        self.bersihkan()
        self.judul("Data Ayam")

        kolom = ("ID", "Jenis Ayam", "Umur", "Kesehatan", "Vaksinasi")
        self.tabel = ttk.Treeview(
            self.konten, columns=kolom, show="headings"
        )

        for nama in kolom:
            self.tabel.heading(nama, text=nama)
            self.tabel.column(nama, anchor="center", width=120)

        self.tabel.pack(fill="both", expand=True, pady=10)
        self.muat_data()

        for nama, perintah in [
            ("Edit Data", self.edit),
            ("Hapus Data", self.hapus)
        ]:
            tk.Button(
                self.konten, text=nama, command=perintah,
                background="#B97891", foreground="white"
            ).pack(side="left", padx=5)


# Mengambil Data
    def muat_data(self):
        for baris in self.tabel.get_children():
            self.tabel.delete(baris)

        for data in ambil_data():
            self.tabel.insert("", "end", values=data)


# Formulir Data
    def formulir(self, judul, data=None):
        jendela = tk.Toplevel(self.jendela)
        jendela.title(judul)
        jendela.geometry("350x350")
        jendela.configure(background="#F7EFF2")

        tk.Label(
            jendela, text="Umur (hari)",
            background="#F7EFF2"
        ).pack(pady=5)

        umur = tk.Entry(jendela)
        umur.pack()

        pilihan = [
            ("Jenis Ayam", ["Ayam Petelur", "Ayam Broiler"], 1),
            ("Kesehatan", ["Sehat", "Tidak Sehat"], 3),
            ("Vaksinasi", ["Sudah", "Belum"], 4)
        ]

        masukan = {}
 
        if data:
            umur.insert(0, data[2])

        for nama, daftar, posisi in pilihan:
            tk.Label(
                jendela, text=nama,
                background="#F7EFF2"
            ).pack(pady=5)

            pilihan_data = ttk.Combobox(
                jendela, values=daftar, state="readonly"
            )
            pilihan_data.pack()

            pilihan_data.current(
                0 if not data else daftar.index(data[posisi])
            )
            masukan[nama] = pilihan_data

        def simpan():
            angka = umur.get().strip()

            if not angka.isdigit() or int(angka) <= 0:
                messagebox.showwarning(
                    "Peringatan", "Umur harus lebih dari 0"
                )
                return

            isi = (
                masukan["Jenis Ayam"].get(),
                int(angka),
                masukan["Kesehatan"].get(),
                masukan["Vaksinasi"].get()
            )

            if data:
                ubah_data(data[0], *isi)
            else:
                tambah_data(*isi)

            jendela.destroy()
            self.data_ayam()

        tk.Button(
            jendela, text="Simpan", command=simpan,
            background="#B97891", foreground="white"
        ).pack(pady=15)


# Tambah dan Edit Data
    def tambah(self):
        self.formulir("Tambah Data Ayam")

    def edit(self):
        pilihan = self.tabel.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan", "Pilih data terlebih dahulu"
            )
            return

        data = self.tabel.item(pilihan[0], "values")
        self.formulir("Edit Data Ayam", data)


# Hapus Data
    def hapus(self):
        pilihan = self.tabel.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan", "Pilih data terlebih dahulu"
            )
            return

        data = self.tabel.item(pilihan[0], "values")

        if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus data?"):
            hapus_data(data[0])
            self.muat_data()


# Tentang Aplikasi
    def tentang(self):
        self.bersihkan()
        self.judul("Tentang Aplikasi")

        tk.Label(
            self.konten,
            text="Aplikasi simulasi Pendataan Ayam Ternak\n\n"
                 "Digunakan untuk mencatat data ayam.\n"
                 "Data meliputi jenis, umur, kesehatan,\n"
                 "dan status vaksinasi.\n\n"
                 "Dibuat menggunakan Python, Tkinter, dan SQLite.",
            background="#F7EFF2", foreground="#96566F",
            font=("Arial", 12), justify="left"
        ).pack(anchor="w", pady=10)