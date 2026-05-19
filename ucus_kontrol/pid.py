class PID:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.onceki_hata = 0
        self.toplam_hata = 0

    def hesapla(self, hata, dt=0.1):
        self.toplam_hata += hata * dt
        turev = (hata - self.onceki_hata) / dt
        self.onceki_hata = hata
        return self.kp * hata + self.ki * self.toplam_hata + self.kd * turev