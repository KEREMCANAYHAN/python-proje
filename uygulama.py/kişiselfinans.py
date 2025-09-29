import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import sqlite3
from matplotlib import pyplot as plt

# Veritabanı
conn = sqlite3.connect("bütçe.db")
c = conn.cursor()
c.execute("""CREATE TABLE IF NOT EXISTS harcamalar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kategori TEXT,
            tur TEXT,
            miktar REAL
)""")
conn.commit()

# Pencere
pencere = tk.Tk()
pencere.title("Kişisel Finans / Bütçe Takip (Gelişmiş)")
pencere.geometry("700x500")

# Girişler
frame_giris = tk.Frame(pencere)
frame_giris.pack(pady=10)

tk.Label(frame_giris, text="Kategori:").grid(row=0, column=0, padx=5)
kategori_giris = tk.Entry(frame_giris, width=20)
kategori_giris.grid(row=0, column=1, padx=5)

tk.Label(frame_giris, text="Tür (Gelir/Gider):").grid(row=0, column=2, padx=5)
tur_giris = tk.Entry(frame_giris, width=20)
tur_giris.grid(row=0, column=3, padx=5)

tk.Label(frame_giris, text="Miktar:").grid(row=0, column=4, padx=5)
miktar_giris = tk.Entry(frame_giris, width=15)
miktar_giris.grid(row=0, column=5, padx=5)

# Tablo
columns = ("id", "kategori", "tur", "miktar")
tree = ttk.Treeview(pencere, columns=columns, show="headings", height=15)
for col in columns:
    tree.heading(col, text=col.capitalize())
tree.pack(pady=10, fill=tk.BOTH, expand=True)

# Verileri tabloya yükle
def tablo_guncelle(filtre=None):
    for row in tree.get_children():
        tree.delete(row)
    if filtre == "Gelir":
        c.execute("SELECT * FROM harcamalar WHERE tur='Gelir'")
    elif filtre == "Gider":
        c.execute("SELECT * FROM harcamalar WHERE tur='Gider'")
    else:
        c.execute("SELECT * FROM harcamalar")
    for row in c.fetchall():
        tree.insert("", tk.END, values=row)

# Fonksiyonlar
def ekle():
    kategori = kategori_giris.get()
    tur = tur_giris.get().capitalize()
    try:
        miktar = float(miktar_giris.get())
    except:
        messagebox.showerror("Hata", "Lütfen geçerli bir sayı girin!")
        return
    if tur not in ["Gelir", "Gider"]:
        messagebox.showerror("Hata", "Tür Gelir veya Gider olmalı!")
        return
    c.execute("INSERT INTO harcamalar (kategori, tur, miktar) VALUES (?, ?, ?)",
              (kategori, tur, miktar))
    conn.commit()
    kategori_giris.delete(0, tk.END)
    tur_giris.delete(0, tk.END)
    miktar_giris.delete(0, tk.END)
    tablo_guncelle()

def sil():
    secili = tree.selection()
    if not secili:
        messagebox.showwarning("Uyarı", "Lütfen silmek için bir satır seçin!")
        return
    for item in secili:
        c.execute("DELETE FROM harcamalar WHERE id=?", (tree.item(item)['values'][0],))
    conn.commit()
    tablo_guncelle()

def duzenle():
    secili = tree.selection()
    if not secili:
        messagebox.showwarning("Uyarı", "Lütfen düzenlemek için bir satır seçin!")
        return
    item = secili[0]
    id_ = tree.item(item)['values'][0]
    kategori = kategori_giris.get()
    tur = tur_giris.get().capitalize()
    try:
        miktar = float(miktar_giris.get())
    except:
        messagebox.showerror("Hata", "Lütfen geçerli bir sayı girin!")
        return
    if tur not in ["Gelir", "Gider"]:
        messagebox.showerror("Hata", "Tür Gelir veya Gider olmalı!")
        return
    c.execute("UPDATE harcamalar SET kategori=?, tur=?, miktar=? WHERE id=?",
              (kategori, tur, miktar, id_))
    conn.commit()
    tablo_guncelle()

def bakiye_goster():
    c.execute("SELECT tur, SUM(miktar) FROM harcamalar GROUP BY tur")
    veri = c.fetchall()
    gelir = gider = 0
    for tur, toplam in veri:
        if tur == "Gelir":
            gelir = toplam
        elif tur == "Gider":
            gider = toplam
    bakiye = gelir - gider
    messagebox.showinfo("Bakiye", f"Gelir: {gelir}\nGider: {gider}\nBakiye: {bakiye}")

def grafik_goster():
    c.execute("SELECT kategori, SUM(miktar) FROM harcamalar WHERE tur='Gider' GROUP BY kategori")
    veri = c.fetchall()
    if not veri:
        messagebox.showinfo("Bilgi", "Henüz gider yok!")
        return
    kategoriler = [i[0] for i in veri]
    miktarlar = [i[1] for i in veri]
    plt.figure(figsize=(6,4))
    plt.bar(kategoriler, miktarlar, color='red')
    plt.title("Kategoriye Göre Giderler")
    plt.ylabel("Miktar")
    plt.show()

# Butonlar
frame_buton = tk.Frame(pencere)
frame_buton.pack(pady=10)

tk.Button(frame_buton, text="Ekle", width=15, command=ekle).grid(row=0, column=0, padx=5)
tk.Button(frame_buton, text="Sil", width=15, command=sil).grid(row=0, column=1, padx=5)
tk.Button(frame_buton, text="Düzenle", width=15, command=duzenle).grid(row=0, column=2, padx=5)
tk.Button(frame_buton, text="Bakiye Göster", width=15, command=bakiye_goster).grid(row=0, column=3, padx=5)
tk.Button(frame_buton, text="Gider Grafiği", width=15, command=grafik_goster).grid(row=0, column=4, padx=5)

# Filtre butonları
frame_filtre = tk.Frame(pencere)
frame_filtre.pack(pady=5)
tk.Label(frame_filtre, text="Filtre:").grid(row=0, column=0)
tk.Button(frame_filtre, text="Tümü", width=10, command=lambda: tablo_guncelle()).grid(row=0, column=1)
tk.Button(frame_filtre, text="Gelir", width=10, command=lambda: tablo_guncelle("Gelir")).grid(row=0, column=2)
tk.Button(frame_filtre, text="Gider", width=10, command=lambda: tablo_guncelle("Gider")).grid(row=0, column=3)

# Başlangıçta tabloyu yükle
tablo_guncelle()

# Pencereyi çalıştır
pencere.mainloop()
conn.close()
