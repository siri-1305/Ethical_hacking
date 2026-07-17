#!/usr/bin/python

import socket

sock = socket.socket(socket.AF_INET , socket.SOCK_STREAM )

host = input("enter the ip address of the host : ")

port = int(input("enter the port number u need to scan : "))

if sock.connect_ex((host,port)):
	print(f"{port} port is closed ")
else:
	print(f"{port} port is open ")


