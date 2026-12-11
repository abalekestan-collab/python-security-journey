# 1. Writing to a file
# "w" means "write mode". This will create the file if it doesn't exist, 
# or overwrite it if it does.
# The 'with' statement automatically closes the file safely when done.

with open("security_log.txt", "w") as file:
    file.write("User: admin\n")
    file.write("Status: Login Successful\n")
    file.write("IP Address: 192.168.1.50\n")

print("File written successfully.")

# 2. Reading from a file
# "r" means "read mode".
with open("security_log.txt", "r") as file:
    content = file.read()
    print("\nHere is the file content:")
    print(content)