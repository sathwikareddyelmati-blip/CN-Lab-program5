import socket

server = socket.socket()
server.bind(("127.0.0.1", 5000))
server.listen(1)

print("Server waiting for client...")
conn, addr = server.accept()
print("Client connected:", addr)

while True:
    data = conn.recv(1024)
    if not data:
        break
    print("Client:", data.decode())
    conn.send(data)

conn.close()
server.close()