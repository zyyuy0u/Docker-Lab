## TCP Server

import socket 
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0", 9999))
server.listen(1)
print("開始等待......")
conn, addr = server.accept()
print("來自", addr)
data = conn.recv(1024)
print("接收完畢", data.decode())
conn.send("收到了".encode())
conn.close()
server.close()
