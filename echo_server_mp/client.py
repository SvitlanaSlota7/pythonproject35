import socket

HOST = '127.0.0.1'
PORT = 65432


def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        try:
            client_socket.connect((HOST, PORT))
            print(f"Успішно підключено до сервера {HOST}:{PORT}")
            print("Введіть повідомлення для відправки (або 'exit' для виходу):")

            while True:
                message = input("Ви: ")
                if message.lower() == 'exit':
                    break

                if not message.strip():
                    continue

                # Відправляємо закодований рядок
                client_socket.sendall(message.encode('utf-8'))

                # відповідь від сервера
                data = client_socket.recv(1024)
                print(f"Сервер повернув: {data.decode('utf-8')}")

        except ConnectionRefusedError:
            print("Не вдалося підключитися. Переконайся, що server.py запущений!")
        except Exception as e:
            print(f"Сталася помилка: {e}")


if __name__ == '__main__':
    start_client()