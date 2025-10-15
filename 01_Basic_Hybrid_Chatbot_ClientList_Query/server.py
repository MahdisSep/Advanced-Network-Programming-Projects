from socket import *
import threading
import select


serverPort = 12000
clients = []

# TCP socket
tcp_socket = socket(AF_INET, SOCK_STREAM)
tcp_socket.bind(("", serverPort))
tcp_socket.listen(2)
print('TCP server ready...')

# UDP socket
udp_socket = socket(AF_INET, SOCK_DGRAM)
udp_socket.bind(("", serverPort))
print('UDP server ready...')

def TCPhandler(tcp_client_socket,tcp_client_address):
    while True:
        try:
            message = tcp_client_socket.recv(1024).decode()
            username, msg_type, content = message.split('/')
            if [username,tcp_client_socket] not in clients:
                clients.append([username,tcp_client_socket])
            
            if msg_type == 'public':
                fullMsg = f'{username}: {content}'
                for client in clients:
                    if client[0] != username:  
                        client[1].send(fullMsg.encode())
                
                
            elif msg_type == 'private':
                receiverName, private_message = content.split(':')
                receiversocket = next((client for client in clients if client[0] == receiverName), None)[1]
                fullMsg = f'private from {username}: {private_message}'
                receiversocket.send(fullMsg.encode())

        except Exception as e:
            print(f"Error: {e}")
            break

    tcp_client_socket.close()
    index = next((i for i, client in enumerate(clients) if client[1] == tcp_client_socket), None)
    clients.pop(index)

def UDPhandler(udp_client_address,tcp_client_address):
    usernames = [client[0] for client in clients]
    answer = ', '.join(usernames)
    udp_socket.sendto(answer.encode(), udp_client_address)

def start_server():
    
    sockets_list = [tcp_socket, udp_socket]
    
    while True:
        # Use select to monitor the sockets for activity
        read_sockets, _, _ = select.select(sockets_list, [], [])

        for sock in read_sockets:
            # TCP connection handling
            if sock == tcp_socket:
                tcp_client_socket, tcp_client_address = tcp_socket.accept()                
                threading.Thread(target=TCPhandler, args=(tcp_client_socket,tcp_client_address)).start()

            # UDP connection handling
            elif sock == udp_socket:
                udp_msg, udp_client_address = udp_socket.recvfrom(1024)
                threading.Thread(target=UDPhandler, args=(udp_client_address,tcp_client_address)).start()
                

start_server()