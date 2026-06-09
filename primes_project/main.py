import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from prime_utils import is_prime

NUMBERS = [
    2, 1099726899285419, 1570341764013157, 1637027521802551,
    1880450821379411, 1893530391196711, 2447109360961063, 3,
    2772290760589219, 3033700317376073, 4350190374376723,
    4350190491008389, 4350190491008390, 4350222956688319,
    2447120421950803, 5
]


def run_with_threads():
    # Використовуємо ThreadPoolExecutor
    with ThreadPoolExecutor() as executor:
        # map зберігає початковий порядок елементів
        results = executor.map(is_prime, NUMBERS)
    return [num for num, prime in zip(NUMBERS, results) if prime]


def run_with_processes():
    # Використовуємо ProcessPoolExecutor
    with ProcessPoolExecutor() as executor:
        results = executor.map(is_prime, NUMBERS)
    return [num for num, prime in zip(NUMBERS, results) if prime]


if __name__ == '__main__':
    print("Запуск фільтрації простих чисел\n")


    start_time = time.perf_counter()
    thread_primes = run_with_threads()
    thread_duration = time.perf_counter() - start_time
    print(f"[Thread] Знайдено {len(thread_primes)} простих чисел.")
    print(f"[Thread] Час виконання: {thread_duration:.4f} секунд.\n")


    start_time = time.perf_counter()
    process_primes = run_with_processes()
    process_duration = time.perf_counter() - start_time
    print(f"[Process] Знайдено {len(process_primes)} простих чисел.")
    print(f"[Process] Час виконання: {process_duration:.4f} секунд.\n")

    # Перевірка синхронності результатів
    assert thread_primes == process_primes, "Результати відрізняються!"
    print("Обидва методи повернули однакові списки чисел.")