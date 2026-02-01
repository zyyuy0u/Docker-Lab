## UDP Server 

import socket

## 建立 UDP Socket 
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

## 設定 IP 與 port 
### 0.0.0.0 代表監聽所有網卡
server.bind(("0.0.0.0", 9999))

print("UDP Server 等待中...")

## 接收資料
data, addr = server.recvfrom(1024)

## 印出資料、來源
print("收到:", data.decode(), "來自:", addr)

## 回傳說收到了 
server.sendto("收到了".encode(), addr)

## 關
server.close()
