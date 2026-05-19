# main.py
import subprocess
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    print("=== FPV DRONE TAKİP SİSTEMİ BAŞLATILIYOR ===")
    print("Uçuş kontrol yazılımı başlatılıyor...")

    try:
        subprocess.run(
            [sys.executable, os.path.join(BASE_DIR, "ucus_kontrol.py")],
            check=True
        )
    except KeyboardInterrupt:
        print("\nSistem durduruldu.")
    except Exception as e:
        print(f"HATA: {e}")

if __name__ == "__main__":
    main()