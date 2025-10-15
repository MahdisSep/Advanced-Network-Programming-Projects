import socket


server_ip = '127.0.0.1'  
server_tcp_port = 12345  # TCP port number
server_udp_port = 54321  # UDP port number

#TCP socket
tcp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
tcp_socket.bind((server_ip, server_tcp_port))
tcp_socket.listen(1)
print("TCP server listening on {}:{}".format(server_ip, server_tcp_port))

#UDP socket
udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
udp_socket.bind((server_ip, server_udp_port))
print("UDP server listening on {}:{}".format(server_ip, server_udp_port))

while True:
    # TCP client connection
    tcp_client_socket, tcp_client_address = tcp_socket.accept()
    print("TCP client connected:", tcp_client_address)

    # UDP client message
    udp_client_message, udp_client_address = udp_socket.recvfrom(1024)
    udp_client_message = udp_client_message.decode()
    print("UDP client message:", udp_client_message)

    # Respond to TCP client
    tcp_response = "TCP response: {}".format(udp_client_message)
    tcp_client_socket.send(tcp_response.encode())
    tcp_client_socket.close()
    print("TCP response sent to:", tcp_client_address)

    # Respond to UDP client
    udp_response = "UDP response: {}".format(udp_client_message)
    udp_socket.sendto(udp_response.encode(), udp_client_address)
    print("UDP response sent to:", udp_client_address)