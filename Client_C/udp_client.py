## UDP Client 
import socket 

## 建立 UDP Socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

## 發送目標
client.sendto("訊息".encode(), ("10.0.10.254", 9999))

## 接收回應
data, addr = client.recvfrom(1024)

print("收到回應:", data.decode())

client.close()

