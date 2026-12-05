import socket
import os

SERVER = ("192.168.219.128", 54321)
TRIES = 3
WAIT = 2

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, 0)
sock.settimeout(WAIT)
print("UDP Hello Client: PID", os.getpid())

greeting = "Hi UDP Hello Server"
got_reply = False
for attempt in range(1, TRIES  + 1):
    sock.sendto(greeting.encode(), SERVER)
    print("Attempt", attempt, ": sent greeting to", SERVER)

    try:
        msg, server = sock.recvfrom(1024)
        print("Received:",msg.decode())
        print("From:",server)
        got_reply = True
        break
    except socket.timeout:
        print(" no reply after",WAIT,"seconds")
if not got_reply:
    print("Gave up: the server is down, or the packets were lost")

sock.close()