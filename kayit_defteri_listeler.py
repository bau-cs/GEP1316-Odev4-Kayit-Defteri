# Alternatif tasarim: sozluk kullanmadan, yalnizca ic ice listeler.
# Her kaydin alan sirasi sabittir:
# 0=ogrenci, 1=tarih, 2=ucak, 3=ucus_turu, 4=egitmen, 5=sure

from datetime import datetime

OGR = 0
TARIH = 1
UCAK = 2
TUR = 3
EGITMEN = 4
SURE = 5
kayitlar = []


def tarih_al(istem):
    while True:
        deger = input(istem).strip()
        try:
            datetime.strptime(deger, "%d.%m.%Y")
            return deger
        except ValueError:
            print("Gecersiz tarih. Ornek: 28.11.2026")


def sure_al():
    while True:
        try:
            deger = float(input("Ucus suresi (saat): ").replace(",", "."))
            if deger > 0:
                return deger
            print("Sure sifirdan buyuk olmalidir.")
        except ValueError:
            print("Sayisal bir sure girin.")


def kayit_ekle(liste):
    print("\n--- Yeni Ucus Kaydi ---")
    ogrenci = input("Ogrenci adi soyadi: ").strip()
    while not ogrenci:
        print("Ogrenci adi bos birakilamaz.")
        ogrenci = input("Ogrenci adi soyadi: ").strip()
    yeni = [
        ogrenci,
        tarih_al("Ucus tarihi (GG.AA.YYYY): "),
        input("Ucak tipi/tescil: ").strip(),
        input("Ucus turu: ").strip(),
        input("Egitmen adi soyadi: ").strip(),
        sure_al()
    ]
    liste.append(yeni)
    print("Kayit basariyla eklendi.")


def kayitlari_listele(liste):
    print("\n--- Ucus Kayitlari ---")
    if not liste:
        print("Henuz kayit bulunmuyor.")
        return
    for sira, kayit in enumerate(liste, start=1):
        print(
            f"{sira}. {kayit[OGR]} | {kayit[TARIH]} | {kayit[UCAK]} | "
            f"{kayit[TUR]} | Egitmen: {kayit[EGITMEN]} | {kayit[SURE]:.1f} saat"
        )


def ogrenciye_gore_ara(liste):
    aranan = input("Aranacak ogrenci adi: ").strip().casefold()
    bulunanlar = [kayit for kayit in liste if aranan in kayit[OGR].casefold()]
    print("\n--- Arama Sonuclari ---")
    if not bulunanlar:
        print("Eslesen kayit bulunamadi.")
    else:
        for kayit in bulunanlar:
            print(f"{kayit[OGR]} | {kayit[TARIH]} | {kayit[UCAK]} | {kayit[SURE]:.1f} saat")


def ucus_ozeti(liste):
    print("\n--- Ucus Ozeti ---")
    if not liste:
        print("Ozet hesaplamak icin once kayit ekleyin.")
        return
    sureler = [kayit[SURE] for kayit in liste]
    toplam = sum(sureler)
    print(f"Toplam kayit: {len(liste)}")
    print(f"Toplam ucus suresi: {toplam:.1f} saat")
    print(f"Ortalama ucus suresi: {toplam / len(sureler):.2f} saat")
    print(f"En uzun ucus suresi: {max(sureler):.1f} saat")


def menu():
    while True:
        print("\n========== UCUS KAYIT DEFTERI ==========")
        print("1 - Yeni ucus kaydi ekle")
        print("2 - Tum kayitlari listele")
        print("3 - Ogrenci adina gore ara")
        print("4 - Ucus suresi ozeti")
        print("0 - Cikis")
        secim = input("Seciminiz: ").strip()
        if secim == "1":
            kayit_ekle(kayitlar)
        elif secim == "2":
            kayitlari_listele(kayitlar)
        elif secim == "3":
            ogrenciye_gore_ara(kayitlar)
        elif secim == "4":
            ucus_ozeti(kayitlar)
        elif secim == "0":
            print("Programdan cikiliyor. Iyi calismalar.")
            break
        else:
            print("Gecersiz secim. Lutfen 0-4 arasinda bir secenek girin.")


if __name__ == "__main__":
    menu()
