import socket
import threading

client = socket.socket()
client.connect(("127.0.0.1", 5001))

def receive():
    while True:
        try:
            msg = client.recv(1024).decode()
            if not msg or msg.lower() == "exit":
                break
            print("\nServer:", msg)
        except:
            break

threading.Thread(target=receive, daemon=True).start()

while True:
    msg = input("Client: ")
    if msg.lower() == "exit":
        break
    client.send(msg.encode())

client.close()