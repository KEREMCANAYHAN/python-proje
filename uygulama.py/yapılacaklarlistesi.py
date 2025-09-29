import tkinter as tk
from tkinter import messagebox

# Pencere
pencere = tk.Tk()
pencere.title("Yapılacaklar Listesi")
pencere.geometry("400x400")

# Liste kutusu
liste = tk.Listbox(pencere, width=40, height=10, font=("Arial", 12))
liste.pack(pady=10)

# Giriş kutusu
giris = tk.Entry(pencere, width=30, font=("Arial", 12))
giris.pack(pady=5)

# Görev ekleme fonksiyonu
def ekle():
    gorev = giris.get()
    if gorev != "":
        liste.insert(tk.END, gorev)
        giris.delete(0, tk.END)
    else:
        messagebox.showwarning("Uyarı", "Lütfen bir görev yazın!")

# Seçili görevi silme fonksiyonu
def sil():
    try:
        secili = liste.curselection()
        liste.delete(secili)
    except:
        messagebox.showwarning("Uyarı", "Lütfen silmek için bir görev seçin!")

# Tamamlandı işaretleme fonksiyonu
def tamamla():
    try:
        secili = liste.curselection()
        gorev = liste.get(secili)
        liste.delete(secili)
        liste.insert(tk.END, f"✔ {gorev}")
    except:
        messagebox.showwarning("Uyarı", "Lütfen işaretlemek için bir görev seçin!")

# Butonlar
tk.Button(pencere, text="Ekle", width=15, command=ekle).pack(pady=5)
tk.Button(pencere, text="Sil", width=15, command=sil).pack(pady=5)
tk.Button(pencere, text="Tamamlandı", width=15, command=tamamla).pack(pady=5)

# Çalıştır
pencere.mainloop()
