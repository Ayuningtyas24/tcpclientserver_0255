import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65437

# ================= SERVER =================
def tcp_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Listening on {HOST}:{PORT}...")

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Connected by {addr}")

            while True:
                data = conn.recv(1024)
                if not data:
                    break

                pesan = data.decode()

                if pesan.lower() == "exit":
                    print("[SERVER] Client keluar")
                    break

                print(f"[SERVER] Diterima: {pesan}")
                conn.sendall(b"Pesan diterima dari server!")

        print("[SERVER] Server berhenti")


# ================= CLIENT =================
def tcp_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print("[CLIENT] Terhubung ke server")

        while True:
            pesan = input("Masukkan pesan (ketik exit untuk keluar): ")

            s.sendall(pesan.encode())

            if pesan.lower() == "exit":
                break

            data = s.recv(1024)
            print(f"[CLIENT] Diterima: {data.decode()}")

        print("[CLIENT] Koneksi ditutup")


# ================= MAIN =================
# menjalankan server di thread
server_thread = threading.Thread(target=tcp_server)
server_thread.start()

# memberi waktu server untuk start
time.sleep(1)

# menjalankan client
tcp_client()