import tkinter as tk

# Pencere oluştur
pencere = tk.Tk()
pencere.title("Vize - Final Hesaplama")
pencere.geometry("350x250")

# Etiketler
tk.Label(pencere, text="Vize Notu (%40):", font=("Arial", 12)).pack(pady=5)
vize_giris = tk.Entry(pencere, width=10, font=("Arial", 12))
vize_giris.pack()

tk.Label(pencere, text="Final Notu (%60):", font=("Arial", 12)).pack(pady=5)
final_giris = tk.Entry(pencere, width=10, font=("Arial", 12))
final_giris.pack()

# Sonuç etiketi
sonuc = tk.Label(pencere, text="", font=("Arial", 14), fg="blue")
sonuc.pack(pady=10)

# Hesaplama fonksiyonu
def hesapla():
    try:
        vize = float(vize_giris.get())
        final = float(final_giris.get())
        ortalama = vize * 0.4 + final * 0.6

        if ortalama >= 60 and final >= 50:
            sonuc.config(text=f"Ortalama: {ortalama:.2f} ✅ Geçti")
        else:
            sonuc.config(text=f"Ortalama: {ortalama:.2f} ❌ Kaldı")
    except:
        sonuc.config(text="Lütfen sayıları doğru girin!")

# Buton
hesapla_buton = tk.Button(pencere, text="Hesapla", font=("Arial", 12), command=hesapla)
hesapla_buton.pack(pady=10)

# Çalıştır
pencere.mainloop()
