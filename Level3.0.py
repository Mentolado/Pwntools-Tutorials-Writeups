from pwn import *

#Set architecture,OS and log level
context(arch="amd64",os="linux",log_level="info")

#Load binary and execute it as a new process
path = "/challenge/pwntools-tutorials-level3.0"
p = process(path)

#Craft and send payload

# Notebook 0: hello  -> CREATED
p.sendlineafter(b"Choice >>", b"1")
p.sendlineafter(b"Input your notebook index:", b"0")
p.sendafter(b"Input your notebook content:", b"hello \x00")

# Notebook 1: world, -> CREATED
p.sendlineafter(b"Choice >>", b"1")
p.sendlineafter(b"Input your notebook index:", b"1")
p.sendafter(b"Input your notebook content:", b"world,\x00")

# Notebook 1: CREATED -> ABANDONED
p.sendlineafter(b"Choice >>", b"2")
p.sendlineafter(b"Input your notebook index:", b"1")

# Notebook 3: magic  -> CREATED
p.sendlineafter(b"Choice >>", b"1")
p.sendlineafter(b"Input your notebook index:", b"3")
p.sendafter(b"Input your notebook content:", b"magic \x00")

# Notebook 5: notebook -> CREATED
p.sendlineafter(b"Choice >>", b"1")
p.sendlineafter(b"Input your notebook index:", b"5")
p.sendafter(b"Input your notebook content:", b"notebook\x00")

# Notebook 5: CREATED -> ABANDONED
p.sendlineafter(b"Choice >>", b"2")
p.sendlineafter(b"Input your notebook index:", b"5")



#Capture the flag
p.sendlineafter(b"Choice >>",b"5")
print(p.recvall().decode())
