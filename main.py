import tkinter as tk
#Arayüz Tasarımı Yapmamızı Sağlıyor tkinter
from tkinter import filedialog
#Arayüzdeki buttona bastığımız da dosya seçme arayüzünü açıp yolu almamızı sağlayan modül

def dosya_sec():
    dosya_yolu = filedialog.askopenfilename()
    #Kullanıcıya giriş dosyasını seçtiriyoruz seçim penceresini açıp yolu veren kod bu
    if dosya_yolu:
         with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            ilk_satir = dosya.readline()
            print(ilk_satir)


pencere = tk.Tk()
#pencere adında bir pencere açıyor
pencere.title("Güvenlik Log Analizcisi")
#açılan pencerinin adını Güvenlik Log Analizcisi yapıyor
dosya_butonu = tk.Button(pencere, text="Dosya seç",command=dosya_sec)
#Açılan pencerinin içinde dosya butonu adında bir button oluşturuyor üstünde de Dosya Seç Yazıyor
dosya_butonu.pack()
#buttonu pencereye oturtuyor yerleştiriyor

pencere.mainloop()
