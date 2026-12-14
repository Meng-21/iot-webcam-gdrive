import shutil

import config


def kirim_antrean():
    for file in sorted(config.ANTRE.glob("*.jpg")):
        try:
            config.FOLDER_DRIVE.mkdir(exist_ok=True)
            shutil.copyfile(file, config.FOLDER_DRIVE / file.name)
            file.replace(config.TERKIRIM / file.name)
            print("Disalin ke Drive:", file.name)
        except OSError as error:
            print("Gagal kirim, dicoba lagi nanti:", error)
            break
