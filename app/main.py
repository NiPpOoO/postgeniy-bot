from fastapi import FastAPI, UploadFile, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import ollama
import json
from pathlib import Path
from typing import List

app = FastAPI(title="ПостГений Backend")

# CORS для ngrok и Telegram WebApp
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Монтируем webapp как /static
app.mount("/static", StaticFiles(directory="webapp"), name="static")

MEDIA_DIR = Path("media")
MEDIA_DIR.mkdir(exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def root():
    with open("webapp/index.html", encoding="utf-8") as f:
        return f.read()

@app.post("/generate_posts")
async def generate_posts_endpoint(
    photos: List[UploadFile] = UploadFile(...),
    keywords: str = Form(...)
):
    if len(photos) != 2:
        raise HTTPException(400, "Нужно ровно 2 фото")

    kw_list = [k.strip() for k in keywords.split(',') if k.strip()]
    if len(kw_list) != 3:
        raise HTTPException(400, "Нужно ровно 3 ключевых слова")

    photo_paths = []
    for photo in photos:
        path = MEDIA_DIR / photo.filename
        with open(path, "wb") as f:
            f.write(await photo.read())
        photo_paths.append(str(path))

    prompt = f"""
Ты — профессиональный SMM-копирайтер с 10-летним опытом.
Напиши 5 разных, ярких, эмоциональных постов для Telegram.

Ключевые слова: {', '.join(kw_list)}
Фото 1: {photo_paths[0]} (опишите, если нужно)
Фото 2: {photo_paths[1]} (опишите, если нужно)

Требования к каждому посту:
- 130–180 символов
- Живой, разговорный язык, как будто пишешь другу
- Обязательно эмодзи (2–4 штуки)
- 3–5 релевантных хэштегов в конце
- Разные стили: один восторженный, один задумчивый, один юмористический, один вдохновляющий, один с вопросом к аудитории

Вывод строго в JSON:
[{{"text": "полный текст поста", "visual": "1 или 2 или new"}}, ...]
"""

    try:
        response = ollama.chat(model="qwen3-coder:30b", messages=[{"role": "user", "content": prompt}])
        posts = json.loads(response['message']['content'])
        return {"posts": posts, "message": "Готово! 5 постов сгенерировано"}
    except Exception as e:
        return {"error": str(e), "message": "Ошибка генерации"}

if __name__ == "__main__":
    print("🚀 FastAPI запущен на http://127.0.0.1:8000")
    print("Модель: qwen3-coder:30b")
    uvicorn.run(app, host="0.0.0.0", port=8000)