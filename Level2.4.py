from pwn import *

#Set architecture,OS and log level
context(arch="amd64",os="linux",log_level="info")

#This helper function continuously reads and prints all remaining output from the binary until the process terminates

def print_lines(io):
    info("Printing io received lines")
    while True: #Starts an infinite loop to read the output line by line
        try:
            line = io.recvline() #Receives the next line of raw bytes from the process
            success(line.decode()) # Converts the raw bytes into a readable string and logs it cleanly using pwntools' formatting
        except EOFError:
            break #Safely catches the EOFError (End of File) raised when the process finishes and closes the connection, exiting the loop cleanly without crashing the script

#Load binary and execute it as a new process
path = "/challenge/pwntools-tutorials-level2.4"
p = process(path)

#Craft and send payload
payload = asm('''
pop rax #Pops the 8-byte value from the top of the stack (pointed to by rsp) into the rax register, subsequently incrementing the stack pointer (rsp) by 8 bytes
sub rax, rbx #Subtracts the value stored in the rbx register from rax and stores the resulting difference back into rax
push rax #Decrements the stack pointer (rsp) by 8 bytes and pushes the modified 8-byte value from rax back onto the top of the stack
''')

p.sendafter("Please give me your assembly in bytes", asm("NOP") + payload)

#Capture the flag
print_lines(p)