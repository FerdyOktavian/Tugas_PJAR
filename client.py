#client

import socket

UDP_IP = "192.168.0.177" 
UDP_PORT = 8501
MESSAGE = b"Halo Ferdy, ini merupakn paket UDP dari Windows! | TUGAS PJAR"

print(f"Nembak paket ke {UDP_IP}:{UDP_PORT}...")

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(MESSAGE, (UDP_IP, UDP_PORT))

print("Pesan terkirim!")