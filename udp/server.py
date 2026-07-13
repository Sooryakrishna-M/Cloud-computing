import socket

s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
s.bind(("localhost",5000))
print("waiting for client")
msg,addr=s.recvfrom(1024)
print("Client:",msg.decode())
s.sendto("Hello client".encode(), addr)
s.close()
