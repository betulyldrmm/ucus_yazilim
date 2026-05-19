# iletisim.py
import socket
import json

class Iletisim:
    def __init__(self, mod="alici", ip="127.0.0.1", port=5005):
        self.mod = mod
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.ip = ip
        self.port = port

        if mod == "alici":
            self.sock.bind((ip, port))
            self.sock.settimeout(0.1)
            print(f"İletişim alıcı başlatıldı: {ip}:{port}")
        else:
            print(f"İletişim gönderici başlatıldı → {ip}:{port}")

    def gonder(self, x_error, y_error, alan_hatasi, hedef_var=True):
        veri = json.dumps({
            "x": x_error,
            "y": y_error,
            "alan": alan_hatasi,
            "hedef_var": hedef_var
        })
        self.sock.sendto(veri.encode(), (self.ip, self.port))

    def al(self):
        try:
            veri, _ = self.sock.recvfrom(1024)
            return json.loads(veri.decode())
        except socket.timeout:
            return None