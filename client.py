import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 12345))

name = input("Name ").capitalize()
client.send(name.encode())

p1 = client.recv(1024).decode()
print(p1)


client.close()