# GEP1316 Kodlama Okuryazarligi - Odev 4
# Pilotaj Kulubu Ucus Kayit Defteri
# Kayitlar, sozluklerden olusan bir listede tutulur.

from datetime import datetime


kayitlar = []


def tarih_al(istem):
    """GG.AA.YYYY biciminde gecerli bir tarih alir."""
    while True:
        tarih = input(istem).strip()
        try:
            datetime.strptime(tarih, "%d.%m.%Y")
            return tarih
        except ValueError:
            print("Gecersiz tarih. Ornek bicim: 28.11.2026")


def pozitif_sayi_al(istem):
    """Sifirdan buyuk bir ucus suresi alir."""
    while True:
        try:
            deger = float(input(istem).replace(",", ".").strip())
            if deger > 0:
                return deger
            print("Ucus suresi sifirdan buyuk olmalidir.")
        except ValueError:
            print("Lutfen sayisal bir deger girin. Ornek: 1.5")


def kayit_ekle(kayit_listesi):
    """Kullanicidan ucus bilgilerini alir ve yeni sozlugu listeye ekler."""
    print("\n--- Yeni Ucus Kaydi ---")
    ogrenci = input("Ogrenci adi soyadi: ").strip()
    while not ogrenci:
        print("Ogrenci adi bos birakilamaz.")
        ogrenci = input("Ogrenci adi soyadi: ").strip()

    tarih = tarih_al("Ucus tarihi (GG.AA.YYYY): ")
    ucak = input("Ucak tipi/tescil: ").strip()
    ucus_turu = input("Ucus turu: ").strip()
    egitmen = input("Egitmen adi soyadi: ").strip()
    sure = pozitif_sayi_al("Ucus suresi (saat): ")

    yeni_kayit = {
        "ogrenci": ogrenci,
        "tarih": tarih,
        "ucak": ucak,
        "ucus_turu": ucus_turu,
        "egitmen": egitmen,
        "sure": sure
    }
    kayit_listesi.append(yeni_kayit)
    print("Kayit basariyla eklendi.")


def kayitlari_listele(kayit_listesi):
    """Tum ucus kayitlarini numarali ve duzenli bicimde listeler."""
    print("\n--- Ucus Kayitlari ---")
    if not kayit_listesi:
        print("Henuz kayit bulunmuyor.")
        return

    for sira, kayit in enumerate(kayit_listesi, start=1):
        print(
            f"{sira}. {kayit['ogrenci']} | {kayit['tarih']} | "
            f"{kayit['ucak']} | {kayit['ucus_turu']} | "
            f"Egitmen: {kayit['egitmen']} | {kayit['sure']:.1f} saat"
        )


def ogrenciye_gore_ara(kayit_listesi):
    """Ogrenci adinin tamaminda veya bir bolumunde arama yapar."""
    aranan = input("Aranacak ogrenci adi: ").strip().casefold()
    if not aranan:
        print("Arama alani bos olamaz.")
        return

    bulunanlar = [
        kayit for kayit in kayit_listesi
        if aranan in kayit["ogrenci"].casefold()
    ]
    print("\n--- Arama Sonuclari ---")
    if not bulunanlar:
        print("Eslesen kayit bulunamadi.")
        return

    for kayit in bulunanlar:
        print(
            f"{kayit['ogrenci']} | {kayit['tarih']} | "
            f"{kayit['ucak']} | {kayit['sure']:.1f} saat"
        )


def ucus_ozeti(kayit_listesi):
    """Toplam, ortalama ve en uzun ucus suresini hesaplar."""
    print("\n--- Ucus Ozeti ---")
    if not kayit_listesi:
        print("Ozet hesaplamak icin once kayit ekleyin.")
        return

    sureler = [kayit["sure"] for kayit in kayit_listesi]
    toplam = sum(sureler)
    ortalama = toplam / len(sureler)
    en_uzun = max(sureler)
    print(f"Toplam kayit: {len(kayit_listesi)}")
    print(f"Toplam ucus suresi: {toplam:.1f} saat")
    print(f"Ortalama ucus suresi: {ortalama:.2f} saat")
    print(f"En uzun ucus suresi: {en_uzun:.1f} saat")


def menu():
    """Programi kullanici cikisi secene kadar calistirir."""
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
