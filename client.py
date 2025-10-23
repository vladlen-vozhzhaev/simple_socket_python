import socket
import threading
import sys

def main():
    try:
        # Подключение к серверу
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect(('127.0.0.1', 9123))
        print("Подключено к серверу")
        print("Введите сообщение:")

        def receive_messages():
            """Поток для приема сообщений от сервера"""
            try:
                while True:
                    response = client_socket.recv(1024).decode('utf-8')
                    if not response:
                        break
                    print(response)
            except:
                print("Потеряно соединение с сервером")
            sys.exit()

        # Запуск потока для получения сообщений
        thread = threading.Thread(target=receive_messages)
        thread.daemon = True
        thread.start()

        # Основной цикл для ввода сообщений
        while True:
            try:
                msg = input()
                client_socket.send(msg.encode('utf-8'))
            except KeyboardInterrupt:
                print("\nОтключение от сервера...")
                break
            except EOFError:
                break
            except Exception:
                break

    except ConnectionRefusedError:
        print("Сервер недоступен!")
    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        if 'client_socket' in locals():
            client_socket.close()

if __name__ == "__main__":
    main()