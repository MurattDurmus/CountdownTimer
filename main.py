import time
import sys


def countdown(t):
    try:
        while t >= 0:
            # Dakika ve saniyeyi hesapla
            mins, secs = divmod(t, 60)
            # Zamanı formatla (00:00 şeklinde)
            timer = '{:02d}:{:02d}'.format(mins, secs)

            # \r imleci satır başına getirir, end='' yeni satıra geçmesini engeller
            print(f"\rKalan Süre: {timer}", end='', flush=True)

            time.sleep(1)
            t -= 1

        print("\nDing Dong! Süre doldu.")  # Alt satıra geçip mesajı ver
    except KeyboardInterrupt:
        print("\nSayaç durduruldu.")


# Kullanıcıdan giriş al
try:
    saniye = input("Kaç saniye sayalım?: ")
    countdown(int(saniye))
except ValueError:
    print("Lütfen geçerli bir sayı girin.")
