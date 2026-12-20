from pwn import *

#Set architecture,OS and log level

context(arch="amd64",os="linux",log_level="info")

#Load binary and execute it as a new process

path = "/challenge/pwntools-tutorials-level0.0"
p = process(path)

#Notice in the source code that function 'bypass_me' returns 1 if "pokemon" has not been sent

#Create and send payload

payload = b"pokemon"
p.sendlineafter(b":)\n###\n", payload)

#Receive flag from the process

flag = p.recvline()

print(f"My flag is: {flag}")