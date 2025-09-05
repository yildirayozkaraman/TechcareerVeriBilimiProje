import random
import statistics

kitaplar = [
    {"isim": "Veri Bilimi 101", "yazar": "Ali", "tur": "Bilim", "satis": 1200, "yil": 2021},
    {"isim": "Python ile Yapay Zeka", "yazar": "Ayşe", "tur": "Bilim", "satis": 950, "yil": 2020},
    {"isim": "İstatistik Temelleri", "yazar": "Ali", "tur": "Akademik", "satis": 700, "yil": 2019},
    {"isim": "Makine Öğrenmesi", "yazar": "Can", "tur": "Bilim", "satis": 1800, "yil": 2022},
    {"isim": "Veri Görselleştirme", "yazar": "Deniz", "tur": "Sanat", "satis": 400, "yil": 2018},
    {"isim": "Matematiksel Modelleme", "yazar": "Ali", "tur": "Akademik", "satis": 1500, "yil": 2021},
    {"isim": "Bilgi Toplumu", "yazar": "Ayşe", "tur": "Sosyal", "satis": 600, "yil": 2022}
]

def en_cok_satan(kitaplar):
    return max(kitaplar, key=lambda x: x["satis"])

def yazar_satislari(kitaplar):
    yazar_toplam = {}
    for kitap in kitaplar:
        yazar = kitap["yazar"]
        if yazar in yazar_toplam:
            yazar_toplam[yazar] += kitap["satis"]
        else:
            yazar_toplam[yazar] = kitap["satis"]
    return yazar_toplam

en_cok_satan_kitap = en_cok_satan(kitaplar)
print("En çok satan kitap:", en_cok_satan_kitap["isim"])
print("Yazar:", en_cok_satan_kitap["yazar"])
print("Satış:", en_cok_satan_kitap["satis"])

print("Yazar satışları:", yazar_satislari(kitaplar))

benzersiz_turler = set(kitap["tur"] for kitap in kitaplar)
print("Benzersiz türler:", benzersiz_turler)

yuksek_satisli_kitaplar = [kitap["isim"] for kitap in kitaplar if kitap["satis"] > 1000]
print("1000'den fazla satışı olan kitaplar:", yuksek_satisli_kitaplar)

yeni_kitaplar = list(filter(lambda x: x["yil"] > 2020, kitaplar))
print("2020'den sonra yayınlanan kitaplar:", yeni_kitaplar)

artirilmis_satislar = list(map(lambda x: x["satis"] * 1.1, kitaplar))
print("Satışları %10 artırılmış liste:", artirilmis_satislar)

siralanmis_kitaplar = sorted(kitaplar, key=lambda x: x["satis"], reverse=True)
print("Satışa göre azalan sıralama:", siralanmis_kitaplar)

ortalama_satis = statistics.mean([kitap["satis"] for kitap in kitaplar])
print("Ortalama satış:", ortalama_satis)

tur_satislari = {}
for kitap in kitaplar:
    tur = kitap["tur"]
    if tur in tur_satislari:
        tur_satislari[tur] += kitap["satis"]
    else:
        tur_satislari[tur] = kitap["satis"]

en_cok_satan_tur = max(tur_satislari, key=tur_satislari.get)
print("En çok satan tür:", en_cok_satan_tur)

standart_sapma = statistics.stdev([kitap["satis"] for kitap in kitaplar])
print("Standart sapma:", standart_sapma)

random.seed(42)
train_size = int(len(kitaplar) * 0.7)
train_indices = random.sample(range(len(kitaplar)), train_size)
test_indices = [i for i in range(len(kitaplar)) if i not in train_indices]

train_data = [kitaplar[i] for i in train_indices]
test_data = [kitaplar[i] for i in test_indices]

print("Train veri boyutu:", len(train_data))
print("Test veri boyutu:", len(test_data))

train_ortalama_satis = statistics.mean([kitap["satis"] for kitap in train_data])
print("Train verisinden ortalama satış:", train_ortalama_satis)

test_yuksek_satisli = [kitap for kitap in test_data if kitap["satis"] > train_ortalama_satis]
print("Test verisinde train ortalamasından yüksek satışlı kitaplar:", test_yuksek_satisli)

test_ortalama = statistics.mean([kitap["satis"] for kitap in test_data])
print("Train seti ortalama:", train_ortalama_satis)
print("Test seti ortalama:", test_ortalama)
print("Fark:", abs(train_ortalama_satis - test_ortalama))
