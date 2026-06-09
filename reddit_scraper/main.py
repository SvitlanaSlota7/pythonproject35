import time
import json
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from scraper_utils import fetch_comments_by_time

SUBREDDIT = "Python"
# Візьмемо для тесту фіксовані таймстампи (проміжок часу за минулі дні)
# Для генерації часових вікон розіб'ємо період на 5 частин - 5 паралельних запитів
START_TIME = 1717934400  # червень 2024 (Unix Timestamp)
END_TIME = 1717977600
CHUNKS_COUNT = 5


def generate_time_chunks(start: int, end: int, count: int):
    """Розбиває загальний відрізок часу на рівні частини для паралельних запитів."""
    step = (end - start) // count
    chunks = []
    for i in range(count):
        chunk_start = start + (i * step)
        # Для останнього чанку беремо точний end, щоб не втратити залишок
        chunk_end = end if i == count - 1 else chunk_start + step
        chunks.append((chunk_start, chunk_end))
    return chunks


def run_with_threads(chunks):
    with ThreadPoolExecutor(max_workers=CHUNKS_COUNT) as executor:
        # Передаємо аргументи у функцію
        futures = [
            executor.submit(fetch_comments_by_time, SUBREDDIT, start, end)
            for start, end in chunks
        ]

        all_comments = []
        for future in futures:
            all_comments.extend(future.result())
    return all_comments


def run_with_processes(chunks):
    with ProcessPoolExecutor(max_workers=CHUNKS_COUNT) as executor:
        futures = [
            executor.submit(fetch_comments_by_time, SUBREDDIT, start, end)
            for start, end in chunks
        ]

        all_comments = []
        for future in futures:
            all_comments.extend(future.result())
    return all_comments


if __name__ == '__main__':
    time_chunks = generate_time_chunks(START_TIME, END_TIME, CHUNKS_COUNT)
    print(f"Сгенеровано {len(time_chunks)} часових проміжків для парсингу.\n")

    # 1. Тестуємо ThreadPoolExecutor
    print("Запуск через ThreadPoolExecutor ")
    start_t = time.perf_counter()
    thread_results = run_with_threads(time_chunks)
    thread_duration = time.perf_counter() - start_t
    print(f"[Потоки] Отримано коментарів: {len(thread_results)}")
    print(f"[Потоки] Час виконання: {thread_duration:.4f} сек.\n")

    # 2. Тестуємо ProcessPoolExecutor
    print("Запуск через ProcessPoolExecutor")
    start_p = time.perf_counter()
    process_results = run_with_processes(time_chunks)
    process_duration = time.perf_counter() - start_p
    print(f"[Процеси] Отримано коментарів: {len(process_results)}")
    print(f"[Процеси] Час виконання: {process_duration:.4f} сек.\n")

    # 3. Обробка результату (сортування за хронологією)
    # Використовуємо результати з потоків (вони ідентичні)
    print("Сортування коментарів у хронологічному порядку")
    # Кожен коментар має ключ 'created_utc'
    sorted_comments = sorted(thread_results, key=lambda x: x.get('created_utc', 0))

    # Збереження у JSON файл
    output_file = "comments_result.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(sorted_comments, f, ensure_ascii=False, indent=4)

    print(f"Успішно збережено {len(sorted_comments)} коментарів у файл '{output_file}'.")