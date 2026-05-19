
from pymavlink import mavutil
import time

# Bağlan
baglanti = mavutil.mavlink_connection('tcp:127.0.0.1:5762')
print("Bağlanıyor...")
baglanti.wait_heartbeat()
print("Bağlandı!")

# GUIDED mod
baglanti.mav.set_mode_send(
    baglanti.target_system,
    mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
    4  # GUIDED mod numarası
)
time.sleep(2)

# ARM
baglanti.arducopter_arm()
baglanti.motors_armed_wait()
print("ARM edildi!")
time.sleep(2)

# Kalk
baglanti.mav.command_long_send(
    baglanti.target_system,
    baglanti.target_component,
    mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
    0, 0, 0, 0, 0, 0, 0, 10
)
print("Kalkıyor...")
time.sleep(8)
# İleri git
baglanti.mav.set_position_target_local_ned_send(
    0,
    baglanti.target_system,
    baglanti.target_component,
    mavutil.mavlink.MAV_FRAME_LOCAL_NED,
    0b0000111111000111,
    0, 0, 0,
    2, 0, 0,  # x=2 m/s ileri
    0, 0, 0,
    0, 0
)
print("İleri gidiyor...")
time.sleep(5)
# Sağa git
baglanti.mav.set_position_target_local_ned_send(
    0,
    baglanti.target_system,
    baglanti.target_component,
    mavutil.mavlink.MAV_FRAME_LOCAL_NED,
    0b0000111111000111,
    0, 0, 0,
    0, 2, 0,  # y=2 m/s sağa
    0, 0, 0,
    0, 0
)
print("Sağa gidiyor...")
time.sleep(5)

# Sola git
baglanti.mav.set_position_target_local_ned_send(
    0,
    baglanti.target_system,
    baglanti.target_component,
    mavutil.mavlink.MAV_FRAME_LOCAL_NED,
    0b0000111111000111,
    0, 0, 0,
    0, -2, 0,  # y=-2 m/s sola
    0, 0, 0,
    0, 0
)
print("Sola gidiyor...")
time.sleep(5)
# Hedefe git (10m ileri, 5m sağa)
baglanti.mav.set_position_target_local_ned_send(
    0,
    baglanti.target_system,
    baglanti.target_component,
    mavutil.mavlink.MAV_FRAME_LOCAL_NED,
    0b0000111111111000,  # sadece pozisyon
    10, 5, -5,           # x=10m ileri, y=5m sağ, z=-5m yüksek
    0, 0, 0,
    0, 0, 0,
    0, 0
)
print("Hedefe gidiyor...")
time.sleep(10)

print("Tamamlandı!")