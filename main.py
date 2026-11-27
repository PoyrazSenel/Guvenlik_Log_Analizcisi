import tkinter as tk
#Arayüz Tasarımı Yapmamızı Sağlıyor tkinter
from tkinter import filedialog
#Arayüzdeki buttona bastığımız da dosya seçme arayüzünü açıp yolu almamızı sağlayan modül

#Kontrol de saydığımız alanlar
LOG_SUTUNLARI = ["tarih", "saat", "kullanıcı", "IP", "sonuç"]

def dosya_sec():
    dosya_yolu = filedialog.askopenfilename()
    #Kullanıcıya giriş dosyasını seçtiriyoruz seçim penceresini açıp yolu veren kod bu
    if not dosya_yolu:
        return
    kayitlar = []
    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            for satir in dosya:
                satir = satir.strip()
                if satir:
                    kayitlar.append(satir)

  

    if not kayitlar:
        onizleme.config(text=f"Dosyada Kayıt Yok...")
        return

    basarili = 0
    basarisiz = 0
    hatali = 0

    for kayit in kayitlar:
        alanlar=kayit.split()
        if len(alanlar) != len(LOG_SUTUNLARI):
            hatali += 1
        elif alanlar[-1] == "BAŞARILI":
            basarili += 1
        elif alanlar[-1] == "BAŞARISIZ":
            basarisiz += 1
        else:
            hatali += 1
        
        onizleme.config(text=(
        f"İlk kayıt: {kayitlar[0]}\n"
        f"Toplam kayıt: {len(kayitlar)}\n"
        f"Başarılı: {basarili} | Başarısız: {basarisiz} | Hatalı: {hatali}"
        ))
    


pencere = tk.Tk()
#pencere adında bir pencere açıyor
pencere.title("Güvenlik Log Analizcisi")
#açılan pencerinin adını Güvenlik Log Analizcisi yapıyor

onizleme = tk.Label(pencere, text="Henüz dosya seçilmedi.")
onizleme.pack()

dosya_butonu = tk.Button(pencere, text="Dosya seç",command=dosya_sec)
#Açılan pencerinin içinde dosya butonu adında bir button oluşturuyor üstünde de Dosya Seç Yazıyor
dosya_butonu.pack()
#buttonu pencereye oturtuyor yerleştiriyor


pencere.mainloop()
