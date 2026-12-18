import socket
import threading

HOST = "127.0.0.1"
PORT = 5555

clients = []
clients_lock = threading.Lock()


def broadcast(message, sender_conn=None):
    with clients_lock:
        for client in list(clients):
            if client != sender_conn:
                try:
                    client.sendall(message)
                except OSError:
                    clients.remove(client)


def handle_client(conn, addr):
    print(f"[CONNECTED] {addr}")
    name = "Unknown"
    try:
        name = conn.recv(1024).decode().strip() or "Anonymous"
        broadcast(f"*** {name} joined the chat ***".encode(), conn)
        conn.sendall(b"Connected! Type 'exit' to leave.")

        while True:
            data = conn.recv(1024)
            if not data:
                break
            msg = data.decode().strip()
            if msg.lower() == "exit":
                break
            print(f"{name}: {msg}")
            broadcast(f"{name}: {msg}".encode(), conn)
    except (ConnectionResetError, OSError):
        pass
    finally:
        with clients_lock:
            if conn in clients:
                clients.remove(conn)
        conn.close()
        broadcast(f"*** {name} left the chat ***".encode())
        print(f"[DISCONNECTED] {addr}")


def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"Chat Server running on {HOST}:{PORT}...")

        while True:
            conn, addr = server.accept()
            with clients_lock:
                clients.append(conn)
            thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            thread.start()


if __name__ == "__main__":
    start_server()
