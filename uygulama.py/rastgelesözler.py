import tkinter as tk
import random

# Pencere oluştur
pencere = tk.Tk()
pencere.title("Rastgele Motivasyon Sözü")
pencere.geometry("400x200")

# Motivasyon sözleri listesi
sozler = [
    "Başarı, küçük çabaların tekrar tekrar tekrarlanmasıdır.",
    "Yapabileceğine inan, başladığın işi bitireceksin.",
    "Her gün yeni bir başlangıçtır.",
    "Hatalar, öğrenmenin bir parçasıdır.",
    "Küçük adımlar büyük fark yaratır.",
    "Pes etme, en karanlık anlar en parlak yıldızları getirir.",
    "Hayallerin peşinden gitmekten korkma."
]

# Sonuç etiketi
etiket = tk.Label(pencere, text="Butona bas ve motivasyonunu al!", wraplength=350, font=("Arial", 12))
etiket.pack(pady=20)

# Fonksiyon
def rastgele_soz():
    soz = random.choice(sozler)
    etiket.config(text=soz)

# Buton
buton = tk.Button(pencere, text="Motivasyon Al!", font=("Arial", 12), command=rastgele_soz)
buton.pack(pady=10)

# Pencereyi çalıştır
pencere.mainloop()
