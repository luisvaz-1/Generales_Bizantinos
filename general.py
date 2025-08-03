import socket
import struct
import hmac
import hashlib
import threading
import time
import sys
from collections import defaultdict
from config import MCAST_GRP, MCAST_PORT, SHARED_SECRET

GENERAL_ID = int(sys.argv[1])  # Ejecutar con: python general.py 1

# Set de IDs de generales
ALL_GENERALS = {1, 2, 3}

# Config malicioso
MALICIOUS = (GENERAL_ID == 2)  # General 2 miente

received_orders = {}
forwarded_to = set()
votes = defaultdict(list)

def validate_signature(message):
    try:
        parts = message.split(":")
        gen_id, order, timestamp, signature = parts
        raw_msg = f"{gen_id}:{order}:{timestamp}"
        expected_sig = hmac.new(SHARED_SECRET, raw_msg.encode(), hashlib.sha256).hexdigest()
        return hmac.compare_digest(expected_sig, signature)
    except:
        return False

def forward_message(msg, sender_id):
    for target_id in ALL_GENERALS:
        if target_id != GENERAL_ID and target_id != sender_id:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
            sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 1)
            sock.sendto(f"FWD:{GENERAL_ID}:{msg}".encode(), (MCAST_GRP, MCAST_PORT))
            sock.close()

def listen():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(('', MCAST_PORT))

    mreq = struct.pack("4sl", socket.inet_aton(MCAST_GRP), socket.INADDR_ANY)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

    print(f"[GENERAL-{GENERAL_ID}] Escuchando...")

    while True:
        data, addr = sock.recvfrom(1024)
        msg = data.decode()

        if msg.startswith("FWD:"):
            _, sender_id, real_msg = msg.split(":", 2)
            sender_id = int(sender_id)
            if real_msg not in forwarded_to:
                forwarded_to.add(real_msg)
                process_message(real_msg, sender_id)
        else:
            process_message(msg, GENERAL_ID)

def process_message(message, sender_id):
    if not validate_signature(message):
        print(f"[GENERAL-{GENERAL_ID}] ⚠️ Firma inválida. Ignorando mensaje.")
        return

    parts = message.split(":")
    gen_id = int(parts[0])
    order = parts[1]

    # Si ya recibió de ese general, no repetir
    if gen_id in received_orders:
        return

    print(f"[GENERAL-{GENERAL_ID}] Recibió de General-{gen_id}: {order}")
    received_orders[gen_id] = order

    # Enviar mensaje alterado si es malicioso
    if MALICIOUS and gen_id != GENERAL_ID:
        order = 'ATTACK' if order == 'RETREAT' else 'RETREAT'
        print(f"[GENERAL-{GENERAL_ID} ⚠️ MALICIOSO] Reenviando orden falsa: {order}")

    # Propagar
    forward_message(message, sender_id)

    # Registrar voto
    votes[gen_id].append(order)

    # Decisión final
    if len(received_orders) == len(ALL_GENERALS):
        decide()

def decide():
    final_votes = []
    for general in sorted(votes.keys()):
        decisions = votes[general]
        vote = max(set(decisions), key=decisions.count)  # mayoría
        final_votes.append(vote)

    final_decision = max(set(final_votes), key=final_votes.count)
    print(f"[GENERAL-{GENERAL_ID}] ✅ DECISIÓN FINAL: {final_decision}")

if __name__ == "__main__":
    threading.Thread(target=listen).start()
