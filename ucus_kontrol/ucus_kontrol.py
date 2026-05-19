from iletisim import Iletisim
from pymavlink import mavutil
from pid import PID
import time

# --- BAĞLANTI ---
baglanti = mavutil.mavlink_connection('tcp:127.0.0.1:5762')
print("Bağlanıyor...")
baglanti.wait_heartbeat()
print("Bağlandı!")

# --- İLETİŞİM (görüntü işlemeden veri al) ---
iletisim = Iletisim(mod="alici")

# --- İNİŞ FONKSİYONU ---
def inis():
    baglanti.mav.command_long_send(
        baglanti.target_system,
        baglanti.target_component,
        mavutil.mavlink.MAV_CMD_NAV_LAND,
        0, 0, 0, 0, 0, 0, 0, 0
    )
    print("İniş komutu gönderildi.")

# --- MEVCUT MODU OKU ---
def modu_oku():
    while True:
        msg = baglanti.recv_match(type='HEARTBEAT', blocking=True, timeout=2)
        if msg is None:
            return None
        if msg.get_type() == "HEARTBEAT":
            if msg.type == mavutil.mavlink.MAV_TYPE_GCS:
                continue
            mod = mavutil.mode_string_v10(msg)
            return mod

# --- PID KONTROLCÜLER ---
yaw_pid      = PID(kp=0.2, ki=0.02, kd=0.0)
pitch_pid    = PID(kp=0.2, ki=0.02, kd=0.0)
throttle_pid = PID(kp=0.5, ki=0.05, kd=0.01)

print("Switch bekleniyor... (GUIDED moda geç)")
otonom_aktif = False

# --- ANA DÖNGÜ ---
while True:
    try:
        mod = modu_oku()

        if mod == "GUIDED" and not otonom_aktif:
            print("GUIDED modu algılandı! Otonom takip başlıyor...")
            otonom_aktif = True
        elif mod == "LAND":
            print("LAND modu algılandı! İniliyor...")
            inis()
            break
        elif mod != "GUIDED":
            if otonom_aktif:
                print("Manuel moda geçildi, otonom durduruldu.")
            otonom_aktif = False

        if otonom_aktif:
            # Görüntü işlemeden gelen veriler
            veri = iletisim.al()
            if veri and veri.get("hedef_var"):
                x_error    = veri["x"]
                y_error    = veri["y"]
                alan_hatasi = veri["alan"]
            else:
                # Hedef kayboldu, dur
                x_error    = 0
                y_error    = 0
                alan_hatasi = 0

            yaw_komutu      = yaw_pid.hesapla(x_error)
            pitch_komutu    = pitch_pid.hesapla(y_error)
            throttle_komutu = throttle_pid.hesapla(alan_hatasi)

            baglanti.mav.set_attitude_target_send(
                0,
                baglanti.target_system,
                baglanti.target_component,
                0b00000111,
                [1, 0, 0, 0],
                0,
                pitch_komutu * 0.01,
                yaw_komutu * 0.01,
                0.5 + throttle_komutu * 0.001
            )

            print(f"[OTONOM] Yaw: {yaw_komutu:.2f} | Pitch: {pitch_komutu:.2f} | Throttle: {throttle_komutu:.2f}")

        time.sleep(0.1)

    except Exception as e:
        print(f"HATA: {e}")
        print("Bağlantı kesildi! Güvenli iniş...")
        try:
            inis()
        except:
            pass
        break