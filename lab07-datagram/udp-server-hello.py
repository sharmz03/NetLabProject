import socket
import os

SERVER_HOST = ""
SERVER_PORT = 54321

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, 0)
sock.bind((SERVER_HOST, SERVER_PORT))

print("UDP Hello Server: PID", os.getpid())
print("Waiting at", sock.getsockname())

while True:
    msg, client = sock.recvfrom(1024)
    print("Received", len(msg), "bytes from", client, ":", msg.decode())

    welcome = "Hi client, welcome to UDP Hello Server"
    sock.sendto(welcome.encode(), client)
    print("Sent welcome to", client)