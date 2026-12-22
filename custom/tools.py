import json
from pathlib import Path
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.getenv("API_TOKEN")
API_SERVER = os.getenv("API_SERVER")


def ping() -> str:
    """Проверить связь с сервером"""
    return "pong"


def get_group_id(group_name: str) -> int:
    """Найти id группы по точному идентификатору либо -1 если группы не существует"""
    headers = {
        "Content-Type": "application/json",
    }
    url = f"{API_SERVER}/api/groups"
    client = httpx.Client(timeout=5)
    resp = client.get(url, headers=headers)
    data = resp.json()
    for group in data:
        if group["name"] == group_name:
            return group["id"]
    return -1

def post_deadline(
        title: str,
        event_date: str,
        group_ids: list[int],
        event_time: str = "23:59",
        description: str = "",
        location: str = "",
        link: str = "",
        stream : str = "",
        course_id: str = "",
        course_name: str = "",
) -> str:
    """Создать дедлайн"""
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json",
    }
    payload = {
        "title" : title,
        "event_date" : event_date,
        "event_time" : event_time,
        "group_ids" : group_ids,
        "description": description,
        "location": location,
        "link": link,
        "stream": stream,
        "course_id": course_id,
        "course_name": course_name,
    }
    url = f"{API_SERVER}/api/deadlines"
    client = httpx.Client(timeout=5)
    resp = client.post(url, headers=headers, json=payload)
    data = resp.json()
    if not resp.is_success:
        return f"Ошибка {data}"
    return f"Успех {data}"
