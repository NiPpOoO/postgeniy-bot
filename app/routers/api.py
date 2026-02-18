from fastapi import APIRouter, UploadFile, Form, HTTPException
from typing import List
from app.services.ollama_integration import generate_posts
import os
from pathlib import Path

router = APIRouter(prefix="/v1")

@router.post("/generate_posts")
async def generate_posts_endpoint(
    photos: List[UploadFile] = UploadFile(...),
    keywords: str = Form(...)
):
    # Валидация
    if len(photos) != 2:
        raise HTTPException(status_code=400, detail="Требуется ровно 2 фото")
    kw_list = keywords.split(',')
    if len(kw_list) != 3:
        raise HTTPException(status_code=400, detail="Требуется ровно 3 ключевых слова, разделённых запятыми")

    # Сохранение файлов (асинхронно)
    media_dir = Path("media")
    media_dir.mkdir(exist_ok=True)
    photo_paths = []
    for photo in photos:
        file_path = media_dir / photo.filename
        contents = await photo.read()
        with open(file_path, "wb") as f:
            f.write(contents)
        photo_paths.append(str(file_path))

    # Генерация
    posts = generate_posts(photo_paths, kw_list)

    return {"posts": posts, "message": "5 постов сгенерировано"}