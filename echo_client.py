import socket

client = socket.socket()
client.connect(("127.0.0.1", 5000))

while True:
    msg = input("Enter message: ")

    if msg.lower() == "exit":
        break

    client.send(msg.encode())
    data = client.recv(1024)

    print("Server:", data.decode())

client.close()