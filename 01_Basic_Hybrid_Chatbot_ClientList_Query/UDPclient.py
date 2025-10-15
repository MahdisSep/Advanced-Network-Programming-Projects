from socket import *
cs = socket(AF_INET,SOCK_DGRAM)
msg = "give me the list of all clients."
cs.sendto(msg.encode(),('localhost',12000))
answer, serverAddress = cs.recvfrom(1024)
print('from server: ',answer.decode())
cs.close()

