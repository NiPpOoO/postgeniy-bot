import ollama
import json
from typing import List

def generate_posts(photo_paths: List[str], keywords: List[str]) -> List[dict]:
    prompt = f"""
    Ты — профессиональный SMM-копирайтер. 
    Генерируй 5 ярких постов для Telegram на основе 2 фото и 3 ключевых слов.
    Ключевые слова: {', '.join(keywords)}
    Фото 1: {photo_paths[0]}
    Фото 2: {photo_paths[1]}
    
    Каждый пост должен быть:
    - 120–180 символов
    - с эмодзи и хэштегами
    - engaging и в разговорном стиле
    
    Вывод строго в JSON:
    [{{"text": "текст поста", "visual": "1 или 2 или new"}} , ... ]
    """

    response = ollama.chat(
        model="qwen3-coder:30b",
        messages=[{"role": "user", "content": prompt}]
    )

    try:
        return json.loads(response['message']['content'])
    except:
        return [{"text": "Ошибка парсинга JSON от модели", "visual": "1"}]