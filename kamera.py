import sys
import time
from datetime import datetime

import cv2

import config

DETIK_PRATINJAU = 5


def ambil_foto():
    if sys.platform == "win32":
        kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    else:
        kamera = cv2.VideoCapture(0)
    try:
        mulai = time.monotonic()
        while True:
            berhasil, frame = kamera.read()
            if not berhasil:
                raise RuntimeError("Webcam gagal membaca gambar")
            frame = cv2.flip(frame, 1)  # efek cermin
            sisa = DETIK_PRATINJAU - (time.monotonic() - mulai)
            if sisa <= 0:
                break
            # angka hitung mundur hanya di layar, tidak ikut tersimpan
            layar = frame.copy()
            cv2.putText(layar, str(int(sisa) + 1), (20, 70),
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 255), 4)
            cv2.imshow("Pratinjau", layar)
            cv2.setWindowProperty("Pratinjau", cv2.WND_PROP_TOPMOST, 1)
            cv2.waitKey(1)
    finally:
        kamera.release()
        cv2.destroyAllWindows()
        cv2.waitKey(1)

    waktu = datetime.now()
    teks = waktu.strftime("%d-%m-%Y %H:%M:%S")
    posisi = (10, frame.shape[0] - 15)
    for warna, tebal in (((0, 0, 0), 4), ((255, 255, 255), 2)):
        cv2.putText(frame, teks, posisi, cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, warna, tebal, cv2.LINE_AA)

    file = config.ANTRE / f"webcam_{waktu:%Y%m%d_%H%M%S}.jpg"
    berhasil, data = cv2.imencode(".jpg", frame)
    if not berhasil:
        raise RuntimeError("Gagal membuat file JPG")
    file.write_bytes(data.tobytes())
    print("Foto diambil:", file.name)
