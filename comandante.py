import socket
import threading
import time
import random
import hmac
import hashlib
from config import MCAST_GRP, MCAST_PORT, SHARED_SECRET

ORDERS = ['ATTACK', 'RETREAT']

def create_signed_message(order, general_id):
    msg = f"{general_id}:{order}:{int(time.time())}"
    signature = hmac.new(SHARED_SECRET, msg.encode(), hashlib.sha256).hexdigest()
    return f"{msg}:{signature}"

def send_order(order, general_id):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 1)
    message = create_signed_message(order, general_id)
    print(f"[COMANDANTE] Enviando orden a General-{general_id}: {order}")
    sock.sendto(message.encode(), (MCAST_GRP, MCAST_PORT))
    sock.close()

def main():
    threads = []
    for i in range(1, 4):
        order = random.choice(ORDERS)
        t = threading.Thread(target=send_order, args=(order, i))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
    print("[COMANDANTE] Todas las órdenes fueron enviadas.")

if __name__ == "__main__":
    main()
