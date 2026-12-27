import socket
import threading

server = socket.socket()
server.bind(("127.0.0.1", 5001))
server.listen(1)

print("Waiting for client...")
conn, addr = server.accept()
print("Client connected")

def receive():
    while True:
        try:
            msg = conn.recv(1024).decode()
            if not msg or msg.lower() == "exit":
                break
            print("\nClient:", msg)
        except:
            break

threading.Thread(target=receive, daemon=True).start()

while True:
    msg = input("Server: ")
    if msg.lower() == "exit":
        break
    conn.send(msg.encode())

conn.close()
server.close()