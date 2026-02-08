"""DuckDuckGo ile seyahat bilgisi arama modülü."""

from ddgs import DDGS


def search_campaigns(user_message: str) -> str:
    """Kullanıcı mesajına göre DuckDuckGo'da arama yapar.

    Returns:
        Düz metin sonuç özeti (AI'a context olarak verilir).
    """
    # Mesajın ilk 12 kelimesini sorgu olarak kullan
    words = user_message.split()[:12]
    query = " ".join(words)

    try:
        results = DDGS().text(query, max_results=5)
    except Exception:
        return ""

    if not results:
        return ""

    lines = []
    for r in results:
        title = r.get("title", "")
        body = r.get("body", "")
        url = r.get("href", "")
        lines.append(f"- {title}: {body} ({url})")

    return "\n".join(lines)
