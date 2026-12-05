from pathlib import Path
import cv2
import numpy as np


def resim_oku(dosya_yolu):
    """Windows'ta Türkçe karakterli klasör yollarında sorun yaşamamak için güvenli okuma."""
    return cv2.imdecode(np.fromfile(dosya_yolu, dtype=np.uint8), cv2.IMREAD_COLOR)


def isik_rengi_bul(bgr_resim):
    # 1. Görüntüyü BGR'dan HSV renk uzayına çevir
    hsv = cv2.cvtColor(bgr_resim, cv2.COLOR_BGR2HSV)

    # 2. Renk aralıklarını tanımla: [H, S, V]
    # Kırmızı iki uçta olduğu için iki aralık veriyoruz
    kirmizi_alt1 = np.array([0, 100, 100])
    kirmizi_ust1 = np.array([10, 255, 255])

    kirmizi_alt2 = np.array([170, 100, 100])
    kirmizi_ust2 = np.array([179, 255, 255])

    sari_alt = np.array([15, 100, 100])
    sari_ust = np.array([35, 255, 255])

    yesil_alt = np.array([40, 80, 80])
    yesil_ust = np.array([90, 255, 255])

    # 3. Maskeleri oluştur (aralıktaki pikseller 255/beyaz, diğerleri 0/siyah)
    maske_k1 = cv2.inRange(hsv, kirmizi_alt1, kirmizi_ust1)
    maske_k2 = cv2.inRange(hsv, kirmizi_alt2, kirmizi_ust2)
    maske_kirmizi = cv2.bitwise_or(maske_k1, maske_k2)

    maske_sari = cv2.inRange(hsv, sari_alt, sari_ust)
    maske_yesil = cv2.inRange(hsv, yesil_alt, yesil_ust)

    # 4. Her maskedeki beyaz piksel sayısını hesapla
    pikseller = {
        "Kirmizi": cv2.countNonZero(maske_kirmizi),
        "Sari": cv2.countNonZero(maske_sari),
        "Yesil": cv2.countNonZero(maske_yesil),
    }

    # 5. En çok piksele sahip rengi seç
    baskin_renk = max(pikseller, key=pikseller.get)

    # Eğer görüntüde belirgin hiçbir renk yoksa Belirsiz döndür
    if pikseller[baskin_renk] < 50:
        return "Belirsiz", pikseller

    return baskin_renk, pikseller


if __name__ == "__main__":
    klasor = Path(__file__).parent
    test_dosyalari = ["kirmizi.jpg", "sari.jpg", "yesil.jpg"]

    for dosya_adi in test_dosyalari:
        yol = klasor / dosya_adi
        if not yol.exists():
            print(f"Uyarı: '{dosya_adi}' bulunamadı, atlanıyor.")
            continue

        resim = resim_oku(yol)
        if resim is None:
            print(f"Hata: '{dosya_adi}' okunamadı (AVIF/bozuk format olabilir).")
            continue

        renk, sayilar = isik_rengi_bul(resim)
        print(f"{dosya_adi} -> Tespit: {renk} | Pikseller: {sayilar}")