import requests
from typing import List, Dict, Any

# Використовуємо відкрите дзеркало PullPush для стабільності без ключів
BASE_URL = "https://api.pullpush.io/reddit/comment/search/"


def fetch_comments_by_time(subreddit: str, after_timestamp: int, before_timestamp: int) -> List[Dict[str, Any]]:
    """
    Завантажує коментарі з конкретного сабреддіту за вказаний проміжок часу.
    """
    params = {
        'subreddit': subreddit,
        'after': after_timestamp,
        'before': before_timestamp,
        'size': 100,  # Максимальна кількість елементів за один запит
        'sort': 'asc'  # Сортування за зростанням часу всередині запиту
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            # PullPush повертають дані у ключі 'data'
            return data.get('data', [])
        else:
            print(f"Помилка API [{response.status_code}] для проміжку {after_timestamp}-{before_timestamp}")
            return []
    except Exception as e:
        print(f"Помилка мережі: {e}")
        return []