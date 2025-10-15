from socket import *
import threading
import sys
import select
import time
from time import gmtime, strftime            


serverName = "localhost"
serverPort = 12000
Sending=False
repeat=False
def receive_message(client_socket):
    while True:
        try:
            readable, _, _ = select.select([client_socket], [], [], 0.1)
            if client_socket in readable:
                message = client_socket.recv(1024).decode()
                task = message[:message.index('/')]
                message = message[message.index('/')+1:]
                global Sending
                global repeat
                if task=="Sign Up":
                    if message=="OK":
                        Sending=True
                        message=""
                    else:
                        repeat=False
                elif task=="Login":
                    if message[:2]=="OK":
                        Sending=True
                        message = message[3:]
                    else:
                        repeat=False
                print(message)
        except Exception as e:
            print(f"Error1: {e}")
            break

def start_client():
    client_socket = socket(AF_INET, SOCK_STREAM)
    client_socket.connect((serverName, serverPort))

    receive_thread = threading.Thread(target=receive_message, args=(client_socket,))
    receive_thread.daemon = True
    receive_thread.start()

    global repeat
    state_status = False
    
    while True:
        if not Sending and not repeat:
            print("1-Sign Up")
            print("2-Login")
            SorL = input()
            print("Username :")
            username = input()
            print("Password :")
            password = input()
            print("state :")
            state = input()
            if state == '1':
                state_status = True
            repeat = True
            if SorL == "1":
                message = "Sign Up/" + username + "/" + password + "/" + state
                client_socket.send(message.encode())
            elif SorL == "2":
                message = "Login/" + username + "/" + password + "/" + state
                client_socket.send(message.encode())
        
        if Sending:
            if not state_status:
                print('you are busy now.')
                time.sleep(86400)
            else:
                print("You can send a message:")
                try:
                    message = input()
                    current_time = strftime("%H:%M", time.localtime())
                    
                    fullMsg = 'sending/'+ current_time + '/' + username + '/' + message
                    if message == "exit":
                        client_socket.close()
                        sys.exit()
                    else:
                        client_socket.send(fullMsg.encode())
                except KeyboardInterrupt:
                    client_socket.close()
                    sys.exit()


        time.sleep(1)
    
start_client()
