import socket import *

server_ip = '127.0.0.1'  
server_port = 12345  

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


client_socket.connect((server_ip, server_port))
print("Connected to server {}:{}".format(server_ip, server_port))

while True:

    message = input("Enter a message (or 'exit server' to quit): ")
    client_socket.send(message.encode())

    if message == 'exit server':
        break

    data = client_socket.recv(1024).decode()
    print("Received from server:", data)

client_socket.close()