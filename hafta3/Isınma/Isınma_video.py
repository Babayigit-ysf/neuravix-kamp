import cv2

cap = cv2.VideoCapture("background_sunshine.mp4")

if not cap.isOpened():
    print("Hata: 'background_sunshine.mp4' açılamadı!")
    exit()

# Çıktı videosunun boyut ve FPS bilgilerini orijinal videodan alıyoruz
genislik = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
yukseklik = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS) or 30.0

# Video yazıcıyı hazırla (mp4v kodeği ile)
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter("cizimli_video.mp4", fourcc, fps, (genislik, yukseklik))

kare_no = 0
while True:
    # Videodan sıradaki kareyi oku (ret: okuma başarılı mı?, kare: o anki fotoğraf)
    ret, kare = cap.read()
    if not ret:
        break  # Video bitti

    kare_no += 1

    # Kareye örnek bir dikdörtgen ve sol üst köşeye kare numarası yaz
    cv2.rectangle(kare, (20, 20), (260, 80), (0, 255, 0), 2)
    cv2.putText(
        kare,
        f"Kare: {kare_no}",
        (35, 62),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (0, 255, 255),
        2,
    )

    # İşlenmiş kareyi yeni videoya yaz
    out.write(kare)

# Kaynakları serbest bırak
cap.release()
out.release()
print(f"cizimli_video.mp4 kaydedildi. Toplam kare: {kare_no}")
