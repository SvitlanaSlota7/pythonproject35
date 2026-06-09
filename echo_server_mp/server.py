import socket
import multiprocessing
import os

HOST = '127.0.0.1'
PORT = 65432  # Порт непривілейований > 1023


def handle_client(conn, addr):
    """Функція виконується в окремому процесі для кожного клієнта."""
    print(f"[ПРОЦЕС {os.getpid()}] Підключено клієнта з адреси: {addr}")
    try:
        while True:
            # Очікуємо дані від клієнта порціями по 1024 байти
            data = conn.recv(1024)
            if not data:
                # Якщо дані не прийшли, клієнт розірвав з'єднання
                print(f"[ПРОЦЕС {os.getpid()}] Клієнт {addr} відключився.")
                break

            print(f"[ПРОЦЕС {os.getpid()}] Отримано: {data.decode('utf-8')} від {addr}")

            # Відправляємо дані назад клієнту (Ехо)
            conn.sendall(data)
    except Exception as e:
        print(f"[ПРОЦЕС {os.getpid()}] Помилка під час роботи з клієнтом {addr}: {e}")
    finally:
        # Закриваємо сокет з'єднання в дочірньому процесі
        conn.close()


def start_server():
    # Створюємо TCP сокет
    # socket.AF_INET - IPv4, socket.SOCK_STREAM - TCP protocol
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        # Дозволяємо повторно використовувати адресу порту відразу після перезапуску
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        server_socket.bind((HOST, PORT))
        server_socket.listen()
        print(f"[ГОЛОВНИЙ ПРОЦЕС {os.getpid()}] Ехо-сервер запущено на {HOST}:{PORT}")
        print("Очікування підключень...")

        while True:
            # Блокується і чекає на нове підключення клієнта
            conn, addr = server_socket.accept()

            # Створюємо новий процес для обробки клієнта
            # Передаємо сокет з'єднання та адресу як аргументи
            p = multiprocessing.Process(target=handle_client, args=(conn, addr))
            p.daemon = True  # Процес завершиться, якщо закриється основна програма
            p.start()

if __name__ == '__main__':
    start_server()