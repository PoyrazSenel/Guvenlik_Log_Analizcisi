import tkinter as tk
#Arayüz Tasarımı Yapmamızı Sağlıyor tkinter
from tkinter import filedialog
#Arayüzdeki buttona bastığımız da dosya seçme arayüzünü açıp yolu almamızı sağlayan modül
from pathlib import Path
#Logo Eklemek İçin Path Modülü

#Kontrol de saydığımız alanlar
LOG_SUTUNLARI = ["tarih", "saat", "kullanıcı", "IP", "sonuç"]

def dosya_sec():
    dosya_yolu = filedialog.askopenfilename(filetypes=[("Metin dosyaları", "*.txt")])
    #Kullanıcıya giriş dosyasını seçtiriyoruz seçim penceresini açıp yolu veren kod bu
    if not dosya_yolu:
        return
    
    def kayitlari_oku(dosya_yolu):
        
        kayitlar = []
        
        with open(dosya_yolu, "r", encoding="utf-8") as dosya:

            satir=dosya.readline()
            while satir:
                temizSatir=satir.strip()
                if temizSatir:
                    kayitlar.append(temizSatir)
                satir=dosya.readline()

        if not kayitlar:
            onizleme.config(text="Dosyada Kayıt Yok...")
            sonuc_etiketi.config(text=" ")
            rapor_butonu.config(state="disabled")
        return kayitlar


    kayitlar=kayitlari_oku(dosya_yolu)

    if not kayitlar:
        onizleme.config(text=f"Dosyada Kayıt Yok...")
        return

    basarili = 0
    basarisiz = 0
    hatali = 0
    kullanici_hatalari = {}
    ip_hatalari = {}
    ardisik = {}
    olasi_girisler = []

    for kayit in kayitlar:
        alanlar=kayit.split()

        if len(alanlar) != len(LOG_SUTUNLARI):
            hatali += 1

        elif alanlar[-1] == "BAŞARILI":
            basarili += 1
            
            kullanici = alanlar[2]

            if ardisik.get(kullanici, 0) >= 3:
                olasi_girisler.append(f"{alanlar[0]} {alanlar[1]} - {kullanici}[OLASI ELE GEÇİRME]")
            ardisik[kullanici] = 0

        elif alanlar[-1] == "BAŞARISIZ":
            basarisiz += 1

            kullanici = alanlar[2]

            ardisik[kullanici] = ardisik.get(kullanici, 0) + 1

            kullanici_hatalari[kullanici] = kullanici_hatalari.get(kullanici, 0) + 1

            ip = alanlar[3]

            ip_hatalari[ip] = ip_hatalari.get(ip, 0) + 1
                        
        else:
            hatali += 1
        
    ortalama=((basarisiz)/len(kayitlar))*100
        
    onizleme.config(text=(
        f"İlk kayıt: {kayitlar[0]}\n"
        f"Toplam kayıt: {len(kayitlar)}\n"
        f"Başarılı: {basarili} | Başarısız: {basarisiz} | Hatalı: {hatali}| Başarısız Giriş Oranı:{round(ortalama,2)}"
    ))
    metin="Kullanıcı Bazlı Başarısız Girişler\n"

    for kullanici, sayi in kullanici_hatalari.items():
        metin += f"\nKullanıcı {kullanici}: {sayi} başarısız giriş"

    metin+="\n\nIP Bazlı Başarısız Girişler\n"

    supheli_ip=[]
    
    for ip, sayi in ip_hatalari.items():
        metin += f"\nIP {ip}: {sayi} başarısız giriş"

        if sayi >= 3:                                 
            metin += " [ŞÜPHELİ]"  
            supheli_ip.append(f"{ip}:{sayi} kez başarısız giriş yaptı") 

    metin += "\n\nOlası ele geçirme olarak işaretlenen girişler:"
    for giris in olasi_girisler:
        metin += f"\n{giris}"

    sonuc_etiketi.config(text=f"{metin}\n")

    def rapor_yaz():
        with open("rapor.txt", "w", encoding="utf-8") as rapor:
                rapor.write("GÜVENLİK LOG ANALİZ RAPORU\n\n")
                rapor.write(f"Toplam kayıt: {len(kayitlar)}\n")
                rapor.write(f"Başarılı giriş: {basarili}\n")
                rapor.write(f"Başarısız giriş: {basarisiz}\n")
                rapor.write(f"Hatalı kayıt: {hatali}\n")
                rapor.write(f"Başarısız giriş oranı: %{round(ortalama,2)}\n\n")
        
                rapor.write("Hangi Hesaba Kaç Kere Başarısız Giriş Yapıldı:\n")
                for kullanici , sayi in kullanici_hatalari.items():
                    rapor.write(f"-Kullanıcı {kullanici}: {sayi} başarısız giriş\n")
        
                rapor.write("\nŞüpheli IP adresleri:\n")
                if supheli_ip:
                    for kayit in supheli_ip:
                        rapor.write(f"- {kayit}\n")
                else:
                    rapor.write("Şüpheli IP bulunmadı.\n")

                rapor.write("\n\nOlası ele geçirme olarak işaretlenen girişler:")
                for giris in olasi_girisler:
                        rapor.write(f"\n{giris}")
    rapor_butonu.config(state="normal",command=rapor_yaz)


    


pencere = tk.Tk()
#pencere adında bir pencere açıyor
logo_yolu = Path(__file__).with_name("logo.ico")
pencere.iconbitmap(str(logo_yolu))
pencere.title("Güvenlik Log Analizcisi")
#açılan pencerinin adını Güvenlik Log Analizcisi yapıyor

onizleme = tk.Label(pencere, text="Henüz dosya seçilmedi.")
onizleme.pack()
sonuc_etiketi = tk.Label(pencere, text="", justify="center" , anchor="center")
sonuc_etiketi.pack(padx=16,pady=8,fill="x")

dosya_butonu = tk.Button(pencere, text="Dosya seç",command=dosya_sec)
#Açılan pencerinin içinde dosya butonu adında bir button oluşturuyor üstünde de Dosya Seç Yazıyor
dosya_butonu.pack(pady=10)
#buttonu pencereye oturtuyor yerleştiriyor

rapor_butonu = tk.Button(pencere, text="Rapor Yazdır", state="disabled")
rapor_butonu.pack(pady=5)


pencere.config(padx=16, pady=12)
pencere.tk.call("tk::PlaceWindow", ".")
pencere.mainloop()
