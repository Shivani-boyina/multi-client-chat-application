import socket
import threading

HOST = '127.0.0.1'
PORT = 12346

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

username = input("Enter your username: ")
client.send(username.encode('utf-8'))

def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            print(message)
        except:
            print("Disconnected from server.")
            break

def write():
    while True:
        try:
            message = input("")
            full_message = f"{username}: {message}"
            client.send(full_message.encode('utf-8'))
        except:
            break

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()

# Keep main thread alive
receive_thread.join()
write_thread.join()
print("Client main thread still running")

