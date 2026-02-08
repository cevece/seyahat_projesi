"""OpenAI API entegrasyonu - chat tabanlı seyahat önerileri."""

import os

from openai import OpenAI

from config import get_system_prompt
from search_engine import search_campaigns

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-4o-mini"


def chat(message: str, history: list[dict]) -> str:
    """Sohbet mesajını işle, internetten ara, AI yanıtı döndür."""

    # Her mesajda internetten arama yap
    campaign_context = search_campaigns(message)

    # Mesaj geçmişini oluştur
    messages = [{"role": "system", "content": get_system_prompt()}]
    messages.extend(history)

    # Kullanıcı mesajı + internet sonuçları
    user_content = message
    if campaign_context:
        user_content += (
            "\n\n[İNTERNETTEN BULUNAN GÜNCEL BİLGİLER:\n"
            f"{campaign_context}\n"
            "Yukarıdaki bilgileri yanıtında MUTLAKA kullan. "
            "Fiyat, link ve detayları paylaş.]"
        )

    messages.append({"role": "user", "content": user_content})

    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
        temperature=0.8,
        max_tokens=3000,
    )

    full = ""
    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta.content:
            full += delta.content
            yield full
