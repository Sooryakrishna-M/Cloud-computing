import socket
c=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
msg=input("Enter the messege:")
c.sendto(msg.encode(),("localhost",5000))
reply,addr=c.recvfrom(1024)
print("Server",reply.decode())
c.close()
