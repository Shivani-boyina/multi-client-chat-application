import socket
import threading

# Server setup
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

HOST = '127.0.0.1'
PORT = 12346

server.bind((HOST, PORT))
server.listen(5)

print("Server is running and waiting for connections...")

clients = []
usernames = []

# Broadcast message to all clients
def broadcast(message):
    for client in clients:
        try:
            client.send(message.encode('utf-8'))
        except:
            pass

# Handle individual client
def handle_client(client):
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            broadcast(message)
        except:
            # If client disconnects
            index = clients.index(client)
            clients.remove(client)
            client.close()
            username = usernames[index]
            usernames.remove(username)
            broadcast(f"{username} has left the chat.")
            print(f"{username} disconnected.")
            break

# Accept incoming connections
def receive_connections():
    while True:
        client, address = server.accept()
        print(f"Connected with {address}")

        # Ask username
        username = client.recv(1024).decode('utf-8')

        usernames.append(username)
        clients.append(client)

        print(f"Username is {username}")
        broadcast(f"\n{username} joined the chat!\n")
        client.send("\nConnected to the server successfully!\n".encode('utf-8'))

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.daemon = True
        thread.start()

receive_connections()
