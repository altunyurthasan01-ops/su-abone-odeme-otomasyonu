import os
while(True):
    print("= ===== Ana Menü =====")
    print("(F) - Fatura ") 
    print("(M) - Müşteri ")
    print("(S) - Sayaç ")
    print("(C) - Çıkış")
    secim = input("Seçiminiz:").upper()
    if(secim=="F"):
        if(os.path.exists("faturalar.ha")==False):
            dosya=open("faturalar.ha","a",encoding="UTF-8")
            dosya.close()
            print("!!! Faturalar dosyası bulunamadı .Yeni dosya oluşturuldu.!")

        while(True):
            Uyeler=[]
            with open("faturalar.ha","r",encoding="utf-8") as dosya:
                for satir in dosya:
                    Uyeler.append(satir.strip())
            print("****** Fatura İşlemleri ******")
            print("1) Ekleme")
            print("2) Silme")
            print("3) Güncelleme")
            print("4) Tümünü silme")
            print("5) Araya ekle")
            print("6) Bul")
            print("7) Sırala")
            print("8) Listele")
            print("9) Ana menüye dön")
            print("0) Çıkış")
            altsecim=input("Seçiminiz:")

            if(altsecim=="1"):
                print("Ekleme İşlemleri")
                while True:
                    abone=input("Abone:")
                    if(len(abone)<2 or (abone.replace(' ','').isalpha()==False)):
                        print("\tAbone sadece Metinsel Karakterler İçermelidir")
                        print("\tTekrar " ,end="")
                    else:
                        break
                while True:
                    aboneadı=input("Abone Adı:")
                    if(len(aboneadı)<2 or (aboneadı.replace(' ','').isalpha()==False)):
                        print("\tAd sadece Metinsel Karakterler İçermelidir")
                        print("\tTekrar ",end="")
                    else:
                        break
                while True:
                    abonesoyad=input("Abone Soyadı:")
                    if(len(abonesoyad)<1 or (abonesoyad.replace(' ','').isalpha()==False)):
                        print("\tSoyad sadece Metinsel Karakterler İçermelidir")
                        print("\tTekrar ",end="")
                    else:
                        break
                while True:
                    durum=input("Abone Durumu:")
                    if(len(durum)<2 or (durum.replace(' ','').isalpha()==False)):
                        print("\tDurum sadece Metinsel Karakterler İçermelidir")
                        print("\tTekrar ",end="")
                    else:
                        break

                with open("faturalar.ha","a",encoding="utf-8") as dosya:
                    dosya.write(abone+"-"+aboneadı+"-"+abonesoyad+"-"+durum+"\n")

            elif(altsecim=="2"):
                    print("\nSilme İşlemleri \n\n Kayıtlı Faturalar ----------")
                    print("SıraNo-Abone-Ad-Soyad-Durum")
                    satirNo=1
                    for satir in Uyeler:
                        print(f"{satirNo}) {satir.strip()}")
                        satirNo+=1
                    silineceksatirno=int(input("Silinecek satır numarasını giriniz:"))
                    del Uyeler[silineceksatirno-1]
                    with open("faturalar.ha","w",encoding="utf-8") as dosya:
                        for abone in Uyeler:
                            dosya.write(abone+"\n")
                    print("Kayıt silindi.")

            elif(altsecim=="3"):
                print("Güncelleme İşlemleri \n \n Kayıtlı Faturalar ----------")
                print("SıraNo-Abone-Ad-Soyad-Durum")
                satirNo=1
                for satir in Uyeler:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                guncelleneceksatirno=int(input("Güncellenecek Satır Numarasını Giriniz:"))
                bilgi=Uyeler[guncelleneceksatirno-1]
                parcalıbilgiler=str(bilgi).split('-')
                while True:
                    abone=input(f"Abone :{parcalıbilgiler[0]} \nYeni Abone :")
                    if(len(abone) <2 or (abone.replace(' ','').isalpha()==False)):
                            print("\tAbone sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar " ,end="")
                    else:
                        break
                while True:
                    aboneadı=input(f"Abone Ad:{parcalıbilgiler[1]} \nYeni Ad:")
                    if(len(aboneadı)<2 or (aboneadı.replace(' ','').isalpha()==False)):
                        print("\tAd sadece Metinsel Karakterler İçermelidir")
                        print("\tTekrar ",end="")
                    else:
                        break
                while True:
                    abonesoyad=input(f"Abone Soyad:{parcalıbilgiler[2]} \nYeni Soyad:")
                    if(len(abonesoyad)<1 or (abonesoyad.replace(' ','').isalpha()==False)):
                            print("\tSoyad sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                    else:
                        break
                while True:
                    durum=input(f"Abone Durum:{parcalıbilgiler[3]} \nYeni Durum:")
                    if(len(durum)<2 or (durum.replace(' ','').isalpha()==False)):
                        print("\tDurum sadece Metinsel Karakterler İçermelidir")
                        print("\tTekrar ",end="")
                    else:
                        break
                Uyeler[guncelleneceksatirno-1]= abone+"-"+aboneadı+"-"+abonesoyad+"-"+durum;
                with open("faturalar.ha","w",encoding="UTF-8") as dosya:
                        for uye in Uyeler:
                            dosya.write(uye+"\n")
                print("Kayıt Güncellendi")

            elif(altsecim=="4"):
                print("Tüm Kayıtları Silme İşlemleri !!!")
                onay=input("Dosyadakit Tüm Kayıtlar Silinecektir.Devam Etmek İstiyormusunuz?(E-H)").upper()
                if(onay=="E"):
                    Uyeler.clear()
                    dosya=open("faturalar.ha","w",encoding="utf-8")
                    dosya.close()
                    print("Dosyadaki Tüm Kayıtlar Silindi...")
                else:
                    print("Silme İşlemi İptal Edildi...")

            elif(altsecim=="5"):
                print("Araya Ekleme İşlemleri \n \n Kayıtlı Faturalar ----------")
                print("SıraNo-Abone-Ad-Soyad-Durum")
                satirNo=1
                for satir in Uyeler:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1
                arayaekleniceksatirno=int(input("Araya Eklenecek satır numarasını giriniz:"))
                while True:
                    abone=input(f"Abone :")
                    if(len(abone)<2 or (abone.replace(' ','').isalpha()==False)):
                            print("Abone sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar " ,end="")
                    else:
                        break
                while True:
                    aboneadı=input(f"Abone Ad:")
                    if(len(aboneadı)<2 or (aboneadı.replace(' ','').isalpha()==False)):
                        print("\tAd sadece Metinsel Karakterler İçermelidir")
                        print("\tTekrar ",end="")
                    else:
                        break
                while True:
                    abonesoyad=input(f"Abone Soyad:")
                    if(len(abonesoyad)<1 or (abonesoyad.replace(' ','').isalpha()==False)):
                            print("\tSoyad sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                    else:
                        break
                while True:
                    durum=input(f"Abone Durum:")
                    if(len(durum)<2 or (durum.replace(' ','').isalpha()==False)):
                        print("\tDurum sadece Metinsel Karakterler İçermelidir")
                        print("\tTekrar ",end="")
                    else:
                        break
                bilgi=abone+"-"+aboneadı+"-"+abonesoyad+"-"+durum
                Uyeler.insert(arayaekleniceksatirno-1,bilgi)
                with open("faturalar.ha","w",encoding="UTF-8") as dosya:
                        for uye in Uyeler:
                            dosya.write(uye+"\n")
                print(f"Kayıt {arayaekleniceksatirno} Nolu Sıraya Eklendi")

            elif(altsecim=="6"):
                print("Arama İşlemleri(Bul)--------")
                print("1- Abone'ye GÖre Ara")
                print("2- Ad'a Göre Ara")
                print("3- Soyad'a Göre Ara")
                print("4- Duruma Göre Ara")
                print("5- Tümünde Ara")
                araSecim =int(input("Seçiniz : "))
                if(int(araSecim)>5):
                    print("Yanlış Seçim")
                    break
                araBilgi = input("Aranacak bilgi : ")
                satirNo = 0
                if int(araSecim)>0 and int(araSecim)<5:
                     for uye in Uyeler:
                         Uyeler = uye.split('-')
                         if (araBilgi in Uyeler[int(araSecim) - 1]):
                            satirNo += 1
                            print(f"{satirNo}) {uye}") 
                elif (int(araSecim) == 5):
                     for uye in Uyeler:
                         if (araBilgi in uye):
                             satirNo += 1
                             print(f"{satirNo}) {uye}")
                if (satirNo == 0):
                     print("Aranan bilgi bulunamadı")
                else:
                     print(f"{satirNo} adet kayıt bulundu")
   
                    
                                
            elif(altsecim=="7"):
                print("Kayıtları Sıralama")
                print("1-Kalıcı Sıralama")
                print("2-Geçici Sıralama")
                sıralamasecim=input("Seçiminiz ").upper()

                if(sıralamasecim=="1"):
                    Uyeler.sort()
                    satirNo=1
                    with open("faturalar.ha","w",encoding="UTF-8") as dosya:
                        for uye in Uyeler:
                            dosya.write(uye+"\n")
                            print(f"{satirNo}) {uye.strip()}")
                            satirNo+=1
                    print("Kayıtlar Sıralı Olarak Dosyaya Yazıldı....")

                elif(sıralamasecim=="2"):
                    Uyeler_kopya=Uyeler
                    Uyeler_kopya.sort()
                    satirNo=1
                    for uye in Uyeler:
                        print(f"{satirNo}) {uye.strip()}")
                        satirNo+=1
                    print("Kayıtlar Geçici Olarak Ekrana Yazdırıldı....")
                    input("Menü İçin Enter'a basın")

            elif(altsecim=="8"):
                print("Dosyada Kayıtlı Üyeler-------")
                print("SıraNo-Abone-Ad-Soyad-Durum-")
                satirNo=1
                for satir in Uyeler:
                    print(f"{satirNo}) {satir.strip()}")
                    satirNo+=1

            elif(altsecim=="9"):
                break 
            elif(altsecim=="0"):
                exit()
            else:
                print("Yanlış Seçim Tekrar Deneyiniz")

    elif(secim=="M"):
            if(os.path.exists("musteriler.ha")==False):
                dosya=open("musteriler.ha","a",encoding="UTF-8")
                dosya.close()
                print("!!! Müşteriler dosyası bulunamadı .Yeni dosya oluşturuldu.!")
            while(True):
                Musteriler=[]
                with open("musteriler.ha","r",encoding="utf-8") as dosya2:
                    for satir in dosya2:
                        Musteriler.append(satir.strip())
                print("****** Fatura İşlemleri ******")
                print("1) Ekleme")
                print("2) Silme")
                print("3) Güncelleme")
                print("4) Tümünü silme")
                print("5) Araya ekle")
                print("6) Bul")
                print("7) Sırala")
                print("8) Listele")
                print("9) Ana menüye dön")
                print("0) Çıkış")
                altsecim=input("Seçiminiz:")
                
                if(altsecim=="1"):
                    print("Ekleme İşlemleri")
                    while True:
                        aboneno=input("Abone Numarası:")
                        if(len(aboneno)!=8 or aboneno.isdigit()==False):
                            print("Abone Numarası 8 rakamdan oluşmalıdır")
                            print("\tTekrar " ,end="")
                        else:
                            break
                    while True: 
                        ad=input("Abone Adı:")
                        if(len(ad)<2 or (ad.replace(' ','').isalpha()==False)):
                            print("\tAd sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        soyad=input("Abone Soyadı:")
                        if(len(soyad)<1 or (soyad.replace(' ','').isalpha()==False)):
                            print("\tSoyad sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        tcno=input("TC Numarası:")
                        if(len(tcno)!=11 or tcno.isdigit()==False):
                            print("TC Numarası 11 rakamdan oluşmalıdır")
                            print("\tTekrar " ,end="")
                        else:
                            break
                    while True:
                        abonedurum=input("Abone Durumu:")
                        if(len(abonedurum)<2 or (abonedurum.replace(' ','').isalpha()==False)):
                            print("\tDurum sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        adres=input("Adres:")
                        if(len(adres)<1 or (adres.replace(' ','').isalpha()==False)):
                            print("\tAdres sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        abonetur=input("Abone Tür:")
                        if(len(abonetur)<1 or (abonetur.replace(' ','').isalpha()==False)):
                            print("\tAbone Türü sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    with open("musteriler.ha","a",encoding="utf-8") as dosya2:
                        dosya2.write(aboneno+"-"+ad+"-"+soyad+"-"+tcno+"-"+adres+"-"+abonetur+"\n")

                elif(altsecim=="2"):
                    print("\nSilme İşlemleri \n\n Kayıtlı Müşteriler ----------")
                    print("SıraNo-AboneNo-Ad-Soyad-TCno-Adres-AboneTur")
                    satirNo=1
                    for satir in Musteriler:
                        print(f"{satirNo}) {satir.strip()}")
                        satirNo+=1
                    silineceksatirno=int(input("Silinecek satır numarasını giriniz:"))
                    del Musteriler[silineceksatirno-1]
                    with open("musteriler.ha","w",encoding="UTF-8") as dosya2:
                        for musteri in Musteriler:
                            dosya2.write(musteri+"\n")
                    print("Kayıt silindi.")
                    
                elif(altsecim=="3"):
                    print("Güncelleme İşlemleri \n \n Kayıtlı Müşteriler ----------")
                    print("SıraNo-AboneNo-Ad-Soyad-TCno-Adres-AboneTur")
                    satirNo=1
                    for satir in Musteriler:
                        print(f"{satirNo}) {satir.strip()}")
                        satirNo+=1
                    guncelleneceksatirno=int(input("Güncellenecek Satır Numarasını Giriniz:"))
                    bilgi=Musteriler[guncelleneceksatirno-1]
                    parcalıbilgiler=str(bilgi).split('-')
                    while True:
                        aboneno=input(f"Abone No:{parcalıbilgiler[0]} \nYeni Abone No:")
                        if(len(aboneno)!=8 or aboneno.isdigit()==False):
                            print("Abone Numarası 8 rakamdan oluşmalıdır")
                            print("\tTekrar " ,end="")
                        else:
                            break
                    while True:
                        ad=input(f"Abone Ad:{parcalıbilgiler[1]} \nYeni Ad:")
                        if(len(ad)<2 or (ad.replace(' ','').isalpha()==False)):
                            print("\tAd sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        soyad=input(f"Abone Soyad:{parcalıbilgiler[2]} \nYeni Soyad:")
                        if(len(soyad)<1 or (soyad.replace(' ','').isalpha()==False)):
                            print("\tSoyad sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        tcno=input(f"Abone TCSİ:{parcalıbilgiler[3]} \nYeni TCno:")
                        if(len(tcno)!=11 or tcno.isdigit()==False):
                            print("TC Numarası 11 rakamdan oluşmalıdır")
                            print("\tTekrar " ,end="")
                        else:
                            break
                    while True:
                        adres=input(f"Abone Adresi:{parcalıbilgiler[4]} \nYeni Adres:")
                        if(len(adres)<1 or (adres.replace(' ','').isalpha()==False)):
                            print("\tAdres sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        abonetur=input(f"Abone Türü:{parcalıbilgiler[5]} \nYeni Abone Tür:")
                        if(len(abonetur)<1 or (abonetur.replace(' ','').isalpha()==False)):
                            print("\tAbone Türü sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    Musteriler[guncelleneceksatirno-1]= aboneno+"-"+ad+"-"+soyad+"-"+tcno+"-"+adres+"-"+abonetur;
                    with open("musteriler.ha","w",encoding="UTF-8") as dosya2:
                            for musteri in Musteriler:
                                dosya2.write(musteri+"\n")
                    print("Kayıt Güncellendi")

                elif(altsecim=="4"):
                    print("Tüm Kayıtları Silme İşlemleri !!!")
                    onay=input("Dosyadakit Tüm Kayıtlar Silinecektir.Devam Etmek İstiyormusunuz?(E-H)").upper()
                    if(onay=="E"):
                        Musteriler.clear()
                        dosya2=open("musteriler.ha","w",encoding="utf-8")
                        dosya2.close()
                        print("Dosyadaki Tüm Kayıtlar Silindi...")
                    else:
                        print("Silme İşlemi İptal Edildi...")

                elif(altsecim=="5"):
                    print("Araya Ekleme İşlemleri \n \n Kayıtlı Faturalar ----------")
                    print("SıraNo-AboneNo-Ad-Soyad-TCno-Adres-AboneTur")
                    satirNo=1
                    for satir in Musteriler:
                        print(f"{satirNo}) {satir.strip()}")
                        satirNo+=1
                    arayaekleniceksatirno=int(input("Araya Eklenecek satır numarasını giriniz:"))
                    while True:
                        aboneno=input(f"Abone No:")
                        if(len(aboneno)!=8 or aboneno.isdigit()==False):
                            print("Abone Numarası 8 rakamdan oluşmalıdır")
                            print("\tTekrar " ,end="")
                        else:
                            break
                    while True:
                        ad=input(f"Müşteri Adı:")
                        if(len(ad)<2 or (ad.replace(' ','').isalpha()==False)):
                            print("\tAd sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        soyad=input(f"Müşteri Soyadı:")
                        if(len(soyad)<1 or (soyad.replace(' ','').isalpha()==False)):
                            print("\tSoyad sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        tcno=input(f"Müşteri TCno:")
                        if(len(tcno)!=11 or tcno.isdigit()==False):
                            print("TC Numarası 11 rakamdan oluşmalıdır")
                            print("\tTekrar " ,end="")
                        else:
                            break
                    while True:
                        adres=input(f"Müşteri Adres:")
                        if(len(adres)<1 or (adres.replace(' ','').isalpha()==False)):
                            print("\tAdres sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        abonetur=input(f"Abone Tür:")
                        if(len(abonetur)<1 or (abonetur.replace(' ','').isalpha()==False)):
                            print("\tAbone Türü sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break

                    bilgi=aboneno+"-"+ad+"-"+soyad+"-"+tcno+"-"+adres+"-"+abonetur
                    Musteriler.insert(arayaekleniceksatirno-1,bilgi)
                    with open("musteriler.ha","w",encoding="UTF-8") as dosya2:
                            for musteri in Musteriler:
                                dosya2.write(musteri+"\n")
                    print(f"Kayıt {arayaekleniceksatirno} Nolu Sıraya Eklendi")

                elif(altsecim=="6"):
                    print("Arama İşlemleri(Bul)--------")
                    print("1- Abone No'ya GÖre Ara")
                    print("2- Ad'a Göre Ara")
                    print("3- Soyad'a Göre Ara")
                    print("4- TCno'ya Göre Ara")
                    print("5- Adres'e Göre Ara")
                    print("6- Abone Türüne Göre Ara")
                    print("7- Tümünde Ara")
                    araSecim = int(input(" Seçiniz : "))
                    if(int(araSecim)>7):
                        print("Yanlış Seçim")
                        break
                    araBilgi = input("Aranacak bilgi : ")
                    satirNo = 0
                    if (int(araSecim)>0 and int(araSecim)<7):
                         for musteri in Musteriler:
                             Musteriler = musteri.split('-')
                             if (araBilgi in Musteriler[araSecim - 1]):
                                 satirNo += 1
                                 print(f"{satirNo}) {musteri}")

                    elif (int(araSecim) == 7):
                         for musteri in Musteriler:
                             if (araBilgi in musteri):
                                 satirNo += 1
                                 print(f"{satirNo}) {musteri}")

                    if (satirNo == 0):
                         print("Aranan bilgi bulunamadı")
                    else:
                         print(f"{satirNo} adet kayıt bulundu")

                elif(altsecim=="7"):
                    print("Kayıtları Sıralama")
                    print("1-Kalıcı Sıralama")
                    print("2-Geçici Sıralama")
                    sıralamasecim=input("Seçiminiz ").upper()
                    if(sıralamasecim=="1"):
                        Musteriler.sort()
                        satirNo=1
                        with open("musteriler.ha","w",encoding="UTF-8") as dosya2:
                            for musteri in Musteriler:
                                dosya2.write(musteri+"\n")
                                print(f"{satirNo}) {musteri.strip()}")
                                satirNo+=1
                        print("Kayıtlar Sıralı Olarak Dosyaya Yazıldı....")

                    elif(sıralamasecim=="2"):
                        Musteriler_kopya=Musteriler
                        Musteriler_kopya.sort()
                        satirNo=1
                        for musteri in Musteriler:
                            print(f"{satirNo}) {musteri.strip()}")
                            satirNo+=1
                        print("Kayıtlar Geçici Olarak Ekrana Yazdırıldı....")
                        input("Menü İçin Enter'a basın")

                elif(altsecim=="8"):
                    print("Dosyada Kayıtlı Müşteriler-------")
                    print("SıraNo-AboneNo-Ad-Soyad-TCno-Adres-AboneTur")
                    satirNo=1
                    for satir in Musteriler:
                        print(f"{satirNo}) {satir.strip()}")
                        satirNo+=1

                elif(altsecim=="9"):
                    break 
                elif(altsecim=="0"):
                    exit()
    elif(secim=="S"):
            if(os.path.exists("sayaclar.ha")==False):
                dosya=open("sayaclar.ha","a",encoding="UTF-8")
                dosya.close()
                print("!!! Sayaçlar dosyası bulunamadı .Yeni dosya oluşturuldu.!")
            while(True):
                Sayaclar=[]
                with open("sayaclar.ha","r",encoding="utf-8") as dosya3:
                    for satir in dosya3:
                        Sayaclar.append(satir.strip())
                print("****** Sayaç İşlemleri ******")
                print("1) Ekleme")
                print("2) Silme")
                print("3) Güncelleme")
                print("4) Tümünü silme")
                print("5) Araya ekle")
                print("6) Bul")
                print("7) Sırala")
                print("8) Listele")
                print("9) Ana menüye dön")
                print("0) Çıkış")
                altsecim=input("Seçiminiz:")
                
                if(altsecim=="1"):
                    print("Ekleme İşlemleri")
                    while True:
                        sayacno=input("Sayaç Numarası:")
                        if(len(sayacno)!=8 or sayacno.isdigit()==False):
                            print("Sayaç Numarası 8 rakamdan oluşmalıdır")
                            print("\tTekrar " ,end="")
                        else:
                            break
                    while True:
                        ilkokuma=input("İlk Okuma:")
                        if(len(ilkokuma)<2 or (ilkokuma.replace(' ','').isalpha()==False)):
                            print("\tİlk Okuma sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        endeks=input("Endeks:")
                        if(len(endeks)<2 or (endeks.replace(' ','').isalpha()==False)):
                            print("\tEndeks sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        sayactur=input("Sayaç Türü:")
                        if(len(ilkokuma)<2 or (ilkokuma.replace(' ','').isalpha()==False)):
                            print("\tİlk Okuma sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    with open("sayaclar.ha","a",encoding="utf-8") as dosya3:
                        dosya3.write(sayacno+"-"+ilkokuma+"-"+endeks+"-"+sayactur+"\n")

                elif(altsecim=="2"):
                    print("\nSilme İşlemleri \n\n Kayıtlı Sayaçlar ----------")
                    print("SıraNo-SayaçNo-İlk Okuma-Endeks-Sayaç Tur")
                    satirNo=1
                    for satir in Sayaclar:
                        print(f"{satirNo}) {satir.strip()}")
                        satirNo+=1
                    silineceksatirno=int(input("Silinecek satır numarasını giriniz:"))
                    del Sayaclar[silineceksatirno-1]
                    with open("sayaclar.ha","w",encoding="UTF-8") as dosya3:
                        for sayac in Sayaclar:
                            dosya3.write(sayac+"\n")
                    print("Kayıt silindi.")
                    
                elif(altsecim=="3"):
                    print("Güncelleme İşlemleri \n \n Kayıtlı Müşteriler ----------")
                    print("SıraNo-SayaçNo-İlk Okuma-Endeks-Sayaç Tur")
                    satirNo=1
                    for satir in Sayaclar:
                        print(f"{satirNo}) {satir.strip()}")
                        satirNo+=1
                    guncelleneceksatirno=int(input("Güncellenecek Satır Numarasını Giriniz:"))
                    bilgi=Sayaclar[guncelleneceksatirno-1]
                    parcalıbilgiler=str(bilgi).split('-')
                    while True:
                        sayacno=input(f"Sayaç No:{parcalıbilgiler[0]} \nYeni Sayaç No:")
                        if(len(sayacno)!=8 or sayacno.isdigit()==False):
                            print("Sayaç Numarası 8 rakamdan oluşmalıdır")
                            print("\tTekrar " ,end="")
                        else:
                            break
                    while True:
                        ilkokuma=input(f"İlk Okuma:{parcalıbilgiler[1]} \nYeni İlk Okuma:")
                        if(len(ilkokuma)<2 or (ilkokuma.replace(' ','').isalpha()==False)):
                            print("\tİlk Okuma sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        endeks=input(f"Endeks:{parcalıbilgiler[2]} \nYeni Endeks:")
                        if(len(endeks)<2 or (endeks.replace(' ','').isalpha()==False)):
                            print("\tEndeks sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        sayactur=input(f"Abone Durum:{parcalıbilgiler[3]} \nYeni Sayaç Tur:")
                        if(len(ilkokuma)<2 or (ilkokuma.replace(' ','').isalpha()==False)):
                            print("\tİlk Okuma sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    Sayaclar[guncelleneceksatirno-1]= sayacno+"-"+ilkokuma+"-"+endeks+"-"+sayactur;
                    with open("sayaclar.ha","w",encoding="UTF-8") as dosya3:
                            for sayac in Sayaclar:
                                dosya3.write(sayac+"\n")
                    print("Kayıt Güncellendi")

                elif(altsecim=="4"):
                    print("Tüm Kayıtları Silme İşlemleri !!!")
                    onay=input("Dosyadakit Tüm Kayıtlar Silinecektir.Devam Etmek İstiyormusunuz?(E-H)").upper()
                    if(onay=="E"):
                        Sayaclar.clear()
                        dosya3=open("sayaclar.ha","w",encoding="utf-8")
                        dosya3.close()
                        print("Dosyadaki Tüm Kayıtlar Silindi...")
                    else:
                        print("Silme İşlemi İptal Edildi...")

                elif(altsecim=="5"):
                    print("Araya Ekleme İşlemleri \n \n Kayıtlı Sayaçlar ----------")
                    print("SıraNo-SayaçNo-İlk Okuma-Endeks-Sayaç Tur")
                    satirNo=1
                    for satir in Sayaclar:
                        print(f"{satirNo}) {satir.strip()}")
                        satirNo+=1
                    arayaekleniceksatirno=int(input("Araya Eklenecek satır numarasını giriniz:"))
                    while True:
                        sayacno=input(f"Sayaç Numarası:")
                        if(len(sayacno)!=8 or sayacno.isdigit()==False):
                            print("Sayaç Numarası 8 rakamdan oluşmalıdır")
                            print("\tTekrar " ,end="")
                        else:
                            break
                    while True:
                        ilkokuma=input(f"İlk Okuma:")
                        if(len(ilkokuma)<2 or (ilkokuma.replace(' ','').isalpha()==False)):
                            print("\tİlk Okuma sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        endeks=input(f"Endeks:")
                        if(len(endeks)<2 or (endeks.replace(' ','').isalpha()==False)):
                            print("\tEndeks sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    while True:
                        sayactur=input(f"Sayaç Türü:")
                        if(len(ilkokuma)<2 or (ilkokuma.replace(' ','').isalpha()==False)):
                            print("\tİlk Okuma sadece Metinsel Karakterler İçermelidir")
                            print("\tTekrar ",end="")
                        else:
                            break
                    bilgi=sayacno+"-"+ilkokuma+"-"+endeks+"-"+sayactur
                    Sayaclar.insert(arayaekleniceksatirno-1,bilgi)
                    with open("sayaclar.ha","w",encoding="UTF-8") as dosya3:
                            for sayac in Sayaclar:
                                dosya3.write(sayac+"\n")
                    print(f"Kayıt {arayaekleniceksatirno} Nolu Sıraya Eklendi")

                elif(altsecim=="6"):
                    print("Arama İşlemleri(Bul)--------")
                    print("1- Sayaç No'ya GÖre Ara")
                    print("2- İlk Okuma'ya Göre Ara")
                    print("3- Endeks'e Göre Ara")
                    print("4- Sayaç Türüne Göre Ara")
                    print("5- Tümünde Ara")
                    araSecim = (input(" Seçiniz : "))
                    if(int(araSecim)>5):
                        print("Yanlış Seçim")
                        break
                    araBilgi = input("Aranacak bilgi : ")
                    satirNo = 0
                    if (int(araSecim)>0 and int(araSecim)<5):
                         for sayac in Sayaclar:
                             Sayaclar = sayac.split('-')
                             if (araBilgi in Sayaclar[int(araSecim) - 1]):
                                 satirNo += 1
                                 print(f"{satirNo}) {sayac}")    
                    elif (int(araSecim) == 5):
                         for sayac in Sayaclar:
                             if (araBilgi in sayac):
                                 satirNo += 1
                                 print(f"{satirNo}) {sayac}")                   
                    if (satirNo == 0):
                         print("Aranan bilgi bulunamadı")
                    else:
                         print(f"{satirNo} adet kayıt bulundu")

                elif(altsecim=="7"):
                    print("Kayıtları Sıralama")
                    print("1-Kalıcı Sıralama")
                    print("2-Geçici Sıralama")
                    sıralamasecim=input("Seçiminiz ").upper()

                    if(sıralamasecim=="1"):
                        Sayaclar.sort()
                        satirNo=1
                        with open("sayaclar.ha","w",encoding="UTF-8") as dosya3:
                            for sayac in Sayaclar:
                                dosya3.write(sayac+"\n")
                                print(f"{satirNo}) {sayac.strip()}")
                                satirNo+=1
                        print("Kayıtlar Sıralı Olarak Dosyaya Yazıldı....")

                    elif(sıralamasecim=="2"):
                        Sayaclar_kopya=Sayaclar
                        Sayaclar_kopya.sort()
                        satirNo=1
                        for sayac in Sayaclar:
                            print(f"{satirNo}) {sayac.strip()}")
                            satirNo+=1
                        print("Kayıtlar Geçici Olarak Ekrana Yazdırıldı....")
                        input("Menü İçin Enter'a basın")

                elif(altsecim=="8"):
                    print("Dosyada Kayıtlı Müşteriler-------")
                    print("SıraNo-SayaçNo-İlk Okuma-Endeks-Sayaç Tur")
                    satirNo=1
                    for satir in Sayaclar:
                        print(f"{satirNo}) {satir.strip()}")
                        satirNo+=1

                elif(altsecim=="9"):
                    break 
                elif(altsecim=="0"):
                    exit()
                


    elif(secim=="C" or secim=="Ç"): 
            print("Çıkış Yapıldı")   
            break
    else:
        print("Yanlış Seçim")