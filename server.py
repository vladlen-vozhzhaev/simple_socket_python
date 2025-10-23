import socket
import threading


def main():
    client_sockets = []
    lock = threading.Lock()

    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind(('localhost', 9123))
        server_socket.listen(5)
        print("Сервер запущен")

        while True:
            client_socket, address = server_socket.accept()
            print("Клиент подключился")

            with lock:
                client_sockets.append(client_socket)

            def handle_client(client_socket):
                try:
                    client_socket.send("Введите имя: ".encode('utf-8'))
                    user_name = client_socket.recv(1024).decode('utf-8')

                    while True:
                        request = client_socket.recv(1024).decode('utf-8')
                        if not request:
                            break

                        message = f"{user_name}: {request}"
                        print(message)

                        with lock:
                            for sock in client_sockets:
                                if sock != client_socket:
                                    try:
                                        sock.send(message.encode('utf-8'))
                                    except:
                                        client_sockets.remove(sock)
                except:
                    print("Клиент отключился")
                    with lock:
                        if client_socket in client_sockets:
                            client_sockets.remove(client_socket)
                    client_socket.close()

            thread = threading.Thread(target=handle_client, args=(client_socket,))
            thread.daemon = True
            thread.start()

    except OSError:
        print("Порт 9123 занят")


if __name__ == "__main__":
    main()