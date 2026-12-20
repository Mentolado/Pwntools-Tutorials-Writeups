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
path = "/challenge/pwntools-tutorials-level2.5"
p = process(path)

#Craft and send payload


#Loads the top value of the stack into RAX
#Checks the value's sign
#Jumps to done if the value is non-negative
#Negates the value if it is negative
#Stores the result back at the top of the stack
payload = asm('''
mov rax, [rsp] 
test rax, rax 
jns done 
neg rax 
done: 
mov [rsp], rax 
''')

p.sendafter("Please give me your assembly in bytes", asm("NOP") + payload)

#Capture the flag
print_lines(p)