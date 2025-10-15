from socket import *
import threading
import sys
import select

serverName = "localhost"
serverPort = 12000

def receive_message(client_socket):
    while True:
        try:
            readable, _, _ = select.select([client_socket], [], [], 0.1)
            if client_socket in readable:
                message = client_socket.recv(1024).decode()
                print(message)
        except Exception as e:
            print(f"Error: {e}")
            break

  

def start_client():
    client_socket = socket(AF_INET, SOCK_STREAM)
    client_socket.connect((serverName, serverPort))

    receive_thread = threading.Thread(target=receive_message, args=(client_socket,))
    receive_thread.daemon = True
    receive_thread.start()

    while True:
        try:
            message = input()
            client_socket.send(message.encode())


        except KeyboardInterrupt:
            client_socket.close()
            sys.exit()

start_client()