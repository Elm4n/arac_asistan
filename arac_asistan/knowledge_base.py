BILGI_TABANI = [
    {
        "kategori": "deger_kaybi",
        "anahtar_kelimeler": [
            "değer kaybı",
            "deger kaybi",
            "araç değer kaybı",
            "arac deger kaybi",
            "kaza sonrası değer",
            "hasar değer kaybı"
        ],
        "cevap": """
Araç değer kaybı, kazadan sonra aracın ikinci el piyasa değerinde yaşanan düşüştür. 
Bu kayıp genellikle aracın piyasa değeri, hasar oranı, onarım maliyeti, yaşı ve kilometresi dikkate alınarak değerlendirilir.

Basit örnek formül:
Araç Değer Kaybı = (Hasar Oranı × Araç Piyasa Değeri) - Onarım Maliyeti

Örneğin aracın piyasa değeri 100.000 TL, hasar oranı %15 ve onarım maliyeti 5.000 TL ise:
(0,15 × 100.000) - 5.000 = 10.000 TL

Bu hesaplama eksper raporu, hasar geçmişi, aracın yaşı ve kilometresi gibi faktörlere göre değişebilir.
"""
    },
    {
        "kategori": "sigorta_beyan",
        "anahtar_kelimeler": [
            "beyan",
            "beyan dilekçesi",
            "sigorta beyanı",
            "hasar beyanı",
            "park halinde zarar",
            "park halinde çarpıldı",
            "park halinde carpti",
            "aracıma zarar verdiler"
        ],
        "cevap": """
Sigorta veya hasar beyanı yazarken olayın açık ve düzenli anlatılması önemlidir.

Standart bir beyan dilekçesi şu bölümlerden oluşabilir:

1. Başlık:
Beyanın sunulacağı kurum yazılır.
Örnek: X Sigorta A.Ş. Hasar Müdürlüğü’ne

2. Kişisel Bilgiler:
Ad, soyad, T.C. kimlik numarası, telefon ve iletişim bilgileri yazılır.

3. Konu:
Beyanın amacı kısa bir cümleyle belirtilir.
Örnek: Kasko hasar beyanımdır.

4. Açıklama:
Olayın ne zaman, nerede ve nasıl gerçekleştiği açıkça anlatılır.
Varsa plaka, poliçe numarası, dosya numarası ve karşı taraf bilgileri eklenir.

5. Talep ve Sonuç:
Gereğinin yapılması istenir.
Örnek: Gereğini bilgilerinize arz ederim.

6. Tarih ve İmza:
Dilekçenin sonuna tarih ve imza eklenir.
"""
    },
    {
        "kategori": "hasar_sureci",
        "anahtar_kelimeler": [
            "kaza yaptım",
            "kaza yaptim",
            "hasar süreci",
            "hasar sureci",
            "sigorta süreci",
            "sigorta sureci",
            "ne yapmalıyım",
            "ne yapmaliyim"
        ],
        "cevap": """
Kaza veya hasar durumunda öncelikle güvenliğin sağlanması gerekir. Araç hareket ettirilmeden önce fotoğraf çekilmesi, varsa karşı taraf bilgileri ve tutanakların hazırlanması önemlidir.

Genel olarak izlenebilecek adımlar:
1. Olay yerinin fotoğraflarını çekin.
2. Karşı taraf varsa plaka, ruhsat ve sigorta bilgilerini alın.
3. Kaza tespit tutanağı veya beyan hazırlayın.
4. Sigorta şirketinizle iletişime geçin.
5. Aracı yetkili servis veya eksper yönlendirmesine göre kontrol ettirin.

Bu süreçte belgelerin eksiksiz tutulması, hasar dosyasının daha hızlı sonuçlanmasını sağlar.
"""
    }
]


def bilgi_cevabi_bul(soru):
    soru_lower = soru.lower()

    for bilgi in BILGI_TABANI:
        for kelime in bilgi["anahtar_kelimeler"]:
            if kelime.lower() in soru_lower:
                return bilgi["cevap"]

    return None