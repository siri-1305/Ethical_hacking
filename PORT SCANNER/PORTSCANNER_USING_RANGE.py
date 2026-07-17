#!/usr/bin/python

import socket
from termcolor import colored
socket.setdefaulttimeout(1)
sock = socket.socket( socket.AF_INET ,socket.SOCK_STREAM )

host = input("enter the ip address of host : ")
n = int(input("enter the number range of ports to scan : "))

for i in range(1,n+1):
	if sock.connect_ex((host,i)):
		print(colored(f"[-]{i} is closed",'red'))
	else:
		print(colored(f"[+]{i} is open",'green'))

