import socket
import threading

def server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(("127.0.0.1", 7000))
    server_socket.listen(1)

    print("Server is waiting...")

    conn, addr = server_socket.accept()
    print("Connected by", addr)

    data = conn.recv(1024).decode()
    print("Client:", data)

    conn.send("Hello Client".encode())

    conn.close()
    server_socket.close()

threading.Thread(target=server).start()

