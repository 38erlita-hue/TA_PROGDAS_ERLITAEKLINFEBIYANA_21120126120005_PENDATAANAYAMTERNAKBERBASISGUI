import tkinter as tk
from tampilan import AplikasiAyam


# Menjalankan Aplikasi
if __name__ == "__main__":
    jendela = tk.Tk()
    aplikasi = AplikasiAyam(jendela)
    jendela.mainloop()