import socket

server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 12345))

server.listen(1)

connection, address = server.accept()

#
print(f'connection: {connection}')
print(f'address: {address}')
#


client_name = connection.recv(1024).decode()
connection.send(f'привет {client_name} на сервере'.encode())

connection.close()
server.close()


