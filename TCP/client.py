import socket
import time

time.sleep(2)  # Give the server time to start

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 7000))

client_socket.send("Hello Server".encode())

response = client_socket.recv(1024).decode()
print("Server:", response)

client_socket.close()
