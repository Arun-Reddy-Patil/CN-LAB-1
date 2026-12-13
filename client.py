import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

message = input("Enter message to send to server: ")
client_socket.sendto(message.encode(), ("127.0.0.1", 5000))

reply, _ = client_socket.recvfrom(1024)
print("Reply from server:", reply.decode())

client_socket.close()