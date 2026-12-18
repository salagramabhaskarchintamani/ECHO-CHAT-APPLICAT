import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    print(f"Connected to Echo Server at {HOST}:{PORT}. Type 'exit' to quit.")

    while True:
        message = input("You: ")
        if message.lower() == "exit":
            break
        client.sendall(message.encode())
        reply = client.recv(1024)
        print(f"Server echoed: {reply.decode()}")
