import socket
import string
from collections import Counter

def find_letters_with_minimum_repetition(input_string,my_dict):

    letter_counts = Counter(input_string)

    min_count = min(letter_counts.values())

    letters_with_minimum_repetition = [
        letter for letter, count in letter_counts.items() if count == min_count
    ]

    max_ascii_Letter=max(letters_with_minimum_repetition , key=ord)

    return my_dict[max_ascii_Letter]

def make_alphabet_dictionary(my_dict):
    
    letters = string.ascii_lowercase
    values = range(0, 13)

    for i in range(0, len(letters), 2):
        key1 = letters[i]
        key2 = letters[i + 1]
        value = values[i // 2]
        my_dict[key1] = value
        my_dict[key2]=value
    return my_dict

def convert_string_to_number(input_string,my_dict):
    
    input_string = input_string.lower()
    result =""
    for i in range(0, len(input_string), 1):
        key = input_string[i]
        if key in my_dict:
            result =result+str( my_dict[key])
    return result


server_ip = '127.0.0.1' 
server_port = 12345  


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


server_socket.bind((server_ip, server_port))


server_socket.listen(1)



client_socket, client_address = server_socket.accept()
print("Client connected:", client_address)

while True:
    
    data = client_socket.recv(1024).decode()
    print("Received from client:", data)

    if data == 'exit server':
        break
    
    my_dict={}
    my_dict =make_alphabet_dictionary(my_dict)

    max_char=find_letters_with_minimum_repetition(data,my_dict)

    ans1=convert_string_to_number(data,my_dict)

    response=str(ans1)+","+str(max_char)
    
    client_socket.send(response.encode())

client_socket.close()
print("Client disconnected")

server_socket.close()