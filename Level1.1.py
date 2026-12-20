from pwn import *

#Set architecture,OS and log level
context(arch="amd64",os="linux",log_level="info")

#Load binary and execute it as a new process
path = "/challenge/pwntools-tutorials-level1.1"
p = process(path)

#Notice in source code:
# int bypass_me(char *buf)
# {
#         int flag = 1;
#         int num;

#         if (buf[0] != 'p' || buf[1] != 0x15) {
#                 flag = 0;
#                 goto out; 
#         }

#         memcpy(&num, buf + 2, 4);
#         if (num != 123456789) {
#                 flag = 0;
#                 goto out;
#         }

#         if (strncmp(buf + 6, "Bypass Me:)", 11)) {
#                 flag = 0;
#                 goto out;
#         }

# out:
#         return flag;
# }

#Create and send payload
p.sendlineafter(b":)\n###\n",
b"p"
+ p8(0x15) #I used p8() because 0x15 is an 8-bit value (1 byte) 
+ p32(123456789) #I used p32() because an int variable occupies 4 bytes, which equals 32 bits.
+ b"Bypass Me:)"
)

#I used the b prefix to send raw bytes, which is standard practice when passing ASCII strings in pwntools

#Capture the flag

flag = p.recvline()

print(f"My flag: {flag}")