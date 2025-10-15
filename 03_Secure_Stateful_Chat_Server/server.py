from socket import *
import threading
import select
import user
from cryptography.fernet import Fernet

serverPort = 12000
allClients = []
onlineClients = []

# TCP socket
tcp_socket = socket(AF_INET, SOCK_STREAM)
tcp_socket.bind(("", serverPort))
tcp_socket.listen(2)
print('TCP server ready...')

# UDP socket
udp_socket = socket(AF_INET, SOCK_DGRAM)
udp_socket.bind(("", serverPort))
print('UDP server ready...')

key=Fernet.generate_key()
fernet=Fernet(key)

def signUp_handler(usernames,passwordd,statee,tcp_client_socket):
    duplicate_user=False
    if len(allClients)==0:
        encMessage = fernet.encrypt(passwordd.encode())
        new_user=user.User(usernames,encMessage)
        new_user.state=statee
        allClients.append(new_user)
    else:
        for each_user in allClients:
            if each_user.username==usernames:
                duplicate_user=True
                break
        if not duplicate_user:
            encMessage = fernet.encrypt(passwordd.encode())
            new_user=user.User(usernames,encMessage)
            new_user.state=statee
            allClients.append(new_user)
    if duplicate_user:
        message="Sign Up/Username is used , Please enter another username."
    else:
        message="Sign Up/OK"
        if [usernames,tcp_client_socket] not in onlineClients:
            onlineClients.append([usernames,tcp_client_socket])
    tcp_client_socket.send(message.encode())

def login_handler(usernames,passwordd,statee,tcp_client_socket):
    print(allClients)
    if len(allClients)==0:
        message="Login/There is no user yet!"
    else:
        for each_user in allClients:
            if each_user.username == usernames:
                decMessage = fernet.decrypt(each_user.password).decode()
                if decMessage == passwordd:
                    client = next((client for client in allClients if client.username == usernames), None)
                    message="Login/OK/"+ "\n".join(client.history)
                    if [usernames,tcp_client_socket] not in onlineClients:
                        onlineClients.append([usernames,tcp_client_socket])
                    each_user.state=statee

                else:
                    message="Login/Your password is wrong!"
                tcp_client_socket.send(message.encode())
                return
        message="Login/You should sign up first!"
        tcp_client_socket.send(message.encode())

def isBusy(rec_username):
    receiver = next((cl for cl in allClients if cl.username == rec_username), None)
    if receiver.state == '1':
        return False
    return True

def sending_handler(msg,tcp_client_socket):
    currTime, username, msg_type, content = msg.split('/')
    
    if msg_type == 'public':
        fullMsg = f'sending/public message from {username} at {currTime} : {content}'
        for client in onlineClients:
            if client[0] != username: 
                if not isBusy(client[0]) :
                    client[1].send(fullMsg.encode())
                    clientt = next((cl for cl in allClients if cl.username == client[0]), None)
                    clientt.history.append(msg)
                else:
                    busyReceiverError = f"sending/you can't send message to {client[0]}. They are busy now."
                    tcp_client_socket.send(busyReceiverError.encode())
    
        
        
    elif msg_type == 'private':
        receiverName, private_msg = content.split(':')
        if not isBusy(receiverName) :
            client = next((client for client in allClients if client.username == receiverName), None)
            client.history.append(msg)
            receiversocket = next((client for client in onlineClients if client[0] == receiverName), None)[1]
            fullMsg = f'sending/private message from {username} at {currTime} : {private_msg}'
            receiversocket.send(fullMsg.encode())
        else:
            busyReceiverError = f"sending/you can't send message to {receiverName}. They are busy now."
            tcp_client_socket.send(busyReceiverError.encode())   
        
    elif msg_type == 'group':
        receivers, group_msg = content.split(':')
        receivers = receivers.split(',')
        for client in onlineClients:
            if client[0] in receivers :  
                if not isBusy(client[0]) :
                    fullMsg = f'sending/group message from {username} at {currTime} : {group_msg}'
                    client[1].send(fullMsg.encode())
                    clientt = next((cl for cl in allClients if cl.username == client[0]), None)
                    clientt.history.append(msg)
                else:
                    busyReceiverError = f"sending/you can't send message to {client[0]}. They are busy now."
                    tcp_client_socket.send(busyReceiverError.encode())   
        


def TCPhandler(tcp_client_socket,tcp_client_address):
    while True:
        try:
            msg = tcp_client_socket.recv(1024).decode()
            sendingMsg = msg[msg.index('/')+1:]
            split_message = msg.split("/")
            task = split_message[0]
            print(task)
            
            if task == 'Login':
                username = split_message[1]
                password = split_message[2]
                state = split_message[3]
                login_handler(username,password,state,tcp_client_socket)
                pass
            elif task == 'Sign Up':
                username=username = split_message[1]
                password = split_message[2]
                state=split_message[3]
                signUp_handler(username,password,state,tcp_client_socket)
                pass
            elif task == 'sending':
                sending_handler(sendingMsg,tcp_client_socket)

        except Exception as e:
            print(f"Server Error: {e}")
            break

    tcp_client_socket.close()
    index = next((i for i, client in enumerate(onlineClients) if client[1] == tcp_client_socket), None)
    onlineClients.pop(index)

def UDPhandler(udp_client_address,tcp_client_address):
    usernames = [client[0] for client in onlineClients]
    answer = ', '.join(usernames)
    udp_socket.sendto(answer.encode(), udp_client_address)

def start_server():
    
    sockets_list = [tcp_socket, udp_socket]
    
    while True:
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