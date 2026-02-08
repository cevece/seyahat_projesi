"""Seyahat Asistanı - Chatbot arayüzü."""

import gradio as gr
from dotenv import load_dotenv

load_dotenv()

from ai_recommender import chat  # noqa: E402  (.env yüklendikten sonra import)

# ── CSS ──────────────────────────────────────────────────────────
CSS = """
.hero-banner {
    background: linear-gradient(135deg, #0061ff 0%, #60efff 100%);
    padding: 1.8rem 1rem;
    border-radius: 16px;
    text-align: center;
    margin-bottom: 1rem;
    color: white;
}
.hero-banner h1 {
    font-size: 2.2rem;
    margin: 0;
    font-weight: 800;
    text-shadow: 0 2px 8px rgba(0,0,0,0.15);
}
.hero-banner p {
    font-size: 1rem;
    margin-top: 0.4rem;
    opacity: 0.9;
}
footer { display: none !important; }
"""

HERO = """
<div class="hero-banner">
    <h1>✈️ Seyahat Asistanı</h1>
    <p>Yapay zeka destekli kişisel tatil danışmanınız — sohbet ederek hayalinizdeki tatili planlayın!</p>
</div>
"""

WELCOME = (
    "Merhaba! Ben senin seyahat asistanınım 🌍\n\n"
    "Bana tatil hayallerini anlat: nereye gitmek istersin, "
    "ne kadar süren var, bütçen ne kadar, nasıl bir tatil istiyorsun?\n\n"
    "Mesela şöyle başlayabilirsin:\n"
    '- *"5 günlük bütçe dostu bir Ege tatili istiyorum"*\n'
    '- *"Eşimle romantik bir balayı planlıyoruz"*\n'
    '- *"Çocuklarla gidilecek tatil önerir misin?"*'
)

# ── Arayüz ───────────────────────────────────────────────────────
with gr.Blocks(title="Seyahat Asistanı") as demo:
    gr.HTML(HERO)

    gr.ChatInterface(
        fn=chat,
        examples=[
            "5 günlük bütçe dostu bir Ege tatili istiyorum",
            "Eşimle romantik bir balayı planlıyoruz, 7 gün, lüks olabilir",
            "Aile ile çocuk dostu bir Akdeniz tatili öner",
            "Kış aylarında kayak tatili için nereye gidebilirim?",
            "Tayland'a 10 günlük macera tatili planla",
        ],
        chatbot=gr.Chatbot(
            height=520,
            placeholder=WELCOME,
        ),
    )

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Ocean(), css=CSS)
