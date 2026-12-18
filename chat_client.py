import socket
import threading

HOST = "127.0.0.1"
PORT = 5555


def receive_messages(client):
    while True:
        try:
            data = client.recv(1024)
            if not data:
                print("\nDisconnected from server.")
                break
            print(f"\r{data.decode()}\nYou: ", end="", flush=True)
        except OSError:
            break


def start_client():
    name = input("Enter your name: ").strip() or "Anonymous"
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    client.sendall(name.encode())

    recv_thread = threading.Thread(target=receive_messages, args=(client,), daemon=True)
    recv_thread.start()

    try:
        while True:
            message = input("You: ")
            client.sendall(message.encode())
            if message.lower() == "exit":
                break
    except (KeyboardInterrupt, OSError):
        pass
    finally:
        client.close()


if __name__ == "__main__":
    start_client()
