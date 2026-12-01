import cv2

# 1. Resmi oku
resim = cv2.imread("sukru_saracoglu_stad_deneme.jpg")

if resim is None:
    print("Hata: 'sukru_saracoglu_stad_deneme.jpg' bulunamadı!")
    exit()

# 2. Şekilleri ve yazıyı çiz (Renkler BGR sırasındadır)
# Dikdörtgen: (resim, sol_ust, sag_alt, renk, kalinlik)
cv2.rectangle(resim, (50, 50), (250, 180), (0, 255, 0), 3)

# Çizgi: (resim, baslangic, bitis, renk, kalinlik)
cv2.line(resim, (50, 220), (300, 220), (255, 0, 0), 2)

# Daire: (resim, merkez, yaricap, renk, kalinlik) -> -1 verilirse içi dolar
cv2.circle(resim, (350, 120), 40, (0, 0, 255), -1)

# Yazı: (resim, metin, sol_alt_konum, font, boyut, renk, kalinlik)
cv2.putText(
    resim,
    "NeuraVix OpenCV",
    (50, 40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1.0,
    (0, 0, 255),
    2,
)

# 3. Yeni dosya olarak kaydet
cv2.imwrite("cizimli_resim.jpg", resim)
print("cizimli_resim.jpg kaydedildi.")