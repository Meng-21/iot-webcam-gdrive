import time

import config
from drive_sync import kirim_antrean
from kamera import ambil_foto


def main():
    config.ANTRE.mkdir(parents=True, exist_ok=True)
    config.TERKIRIM.mkdir(parents=True, exist_ok=True)
    print("Program berjalan. Tekan Ctrl+C untuk berhenti.")
    jadwal = time.monotonic()
    siklus = 0
    jumlah_foto = 0
    try:
        while True:
            siklus += 1
            try:
                ambil_foto()
                jumlah_foto += 1
            except Exception as error:
                print("Gagal ambil foto:", error)
            kirim_antrean()
            jadwal += config.INTERVAL
            time.sleep(max(0, jadwal - time.monotonic()))
    except KeyboardInterrupt:
        print(f"\nProgram dihentikan. Siklus: {siklus}, foto diambil: {jumlah_foto}")


if __name__ == "__main__":
    main()
