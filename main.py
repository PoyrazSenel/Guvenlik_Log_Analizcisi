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
    kullanici_hatalari = {}
    ip_hatalari = {}

    for kayit in kayitlar:
        alanlar=kayit.split()
        if len(alanlar) != len(LOG_SUTUNLARI):
            hatali += 1
        elif alanlar[-1] == "BAŞARILI":
            basarili += 1
        elif alanlar[-1] == "BAŞARISIZ":
            basarisiz += 1

            kullanici = alanlar[2]
            ip = alanlar[3]
            kullanici_hatalari[kullanici] = kullanici_hatalari.get(kullanici, 0) + 1
            ip_hatalari[ip] = ip_hatalari.get(ip, 0) + 1
        else:
            hatali += 1
        ortalama=((basarisiz+hatali)/len(kayitlar))*100
        
        onizleme.config(text=(
        f"İlk kayıt: {kayitlar[0]}\n"
        f"Toplam kayıt: {len(kayitlar)}\n"
        f"Başarılı: {basarili} | Başarısız: {basarisiz} | Hatalı: {hatali}| Başarısız Giriş Oranı:{round(ortalama,2)}"
        ))
    metin="Kullanıcıların Bazlı Başarısız Girişler\n"

    for kullanici, sayi in kullanici_hatalari.items():
        metin += f"\nKullanıcı {kullanici}: {sayi} başarısız giriş"

    metin+="\n\nIP Bazlı Başarısız Girişler\n"
    
    for ip, sayi in ip_hatalari.items():
        metin += f"\nIP {ip}: {sayi} başarısız giriş"
    sonuc_etiketi.config(text=f"{metin}\n")
    


pencere = tk.Tk()
#pencere adında bir pencere açıyor
pencere.title("Güvenlik Log Analizcisi")
#açılan pencerinin adını Güvenlik Log Analizcisi yapıyor

onizleme = tk.Label(pencere, text="Henüz dosya seçilmedi.")
onizleme.pack()
sonuc_etiketi = tk.Label(pencere, text="", justify="left")
sonuc_etiketi.pack()

dosya_butonu = tk.Button(pencere, text="Dosya seç",command=dosya_sec)
#Açılan pencerinin içinde dosya butonu adında bir button oluşturuyor üstünde de Dosya Seç Yazıyor
dosya_butonu.pack()
#buttonu pencereye oturtuyor yerleştiriyor


pencere.mainloop()
