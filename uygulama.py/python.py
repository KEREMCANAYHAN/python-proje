import tkinter as tk

# Pencere
pencere = tk.Tk()
pencere.title("Mini Hesap Makinesi")
pencere.geometry("300x350")

# Giriş alanı
giris = tk.Entry(pencere, width=25, font=("Arial", 14))
giris.pack(pady=10)

# Sonuç alanı
sonuc = tk.Label(pencere, text="", font=("Arial", 14))
sonuc.pack(pady=10)

# Hesaplama fonksiyonu
def hesapla():
    try:
        ifade = giris.get()
        sonuc.config(text=f"Sonuç: {eval(ifade)}")
    except:
        sonuc.config(text="Hata!")

# Temizleme fonksiyonu
def temizle():
    giris.delete(0, tk.END)
    sonuc.config(text="")

# Butonlar
buton_hesapla = tk.Button(pencere, text="Hesapla", width=15, command=hesapla)
buton_hesapla.pack(pady=5)

buton_temizle = tk.Button(pencere, text="Temizle", width=15, command=temizle)
buton_temizle.pack(pady=5)

# Pencereyi çalıştır
pencere.mainloop()
