from pwn import *

#Set architecture,OS and log level
context(arch="amd64",os="linux",log_level="info")

#Load binary and execute it as a new process
path = "/challenge/pwntools-tutorials-level1.0"
p = process(path)

# Notice in the source code:
#
# int bypass_me(char *buf)
# {
#     unsigned int magic = 0xdeadbeef;
#
#     if (!strncmp(buf, (char *)&magic, 4)) {
#         return 1;
#     }
#
#     return 0;
# }

#Create and send payload

# An unsigned int occupies 4 bytes (32 bits)
# Therefore, we use p32() to pack the value into a 32-bit representation

p.sendlineafter(b":)\n###\n",p32(0xdeadbeef))

#Capture the flag

flag = p.recvline()

print(f"My flag: {flag}")