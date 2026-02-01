## TCP Client

import socket

## 建立 TCP Socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 

## 連線到 Server
client.connect(("123.12.1.32", 9999))

## 發送資料
client.send("Hello from B".encode())

## 收到回應
data = client.recv(1024)

## 印出回應
print("收到回應:", data.decode())

## 關閉連線
client.close()


