# ✈️ Seyahat Asistanı

Yapay zeka destekli, internetten güncel bilgi çeken chatbot tarzı seyahat danışmanı.

## Özellikler

- **Chatbot arayüzü** — Gradio tabanlı, sohbet ederek tatil planlama
- **Güncel bilgi** — DuckDuckGo ile gerçek zamanlı kampanya, fiyat ve otel araması
- **AI önerileri** — OpenAI GPT-4o-mini ile kişiselleştirilmiş tatil önerileri (streaming)
- **Türkçe** — Tamamen Türkçe arayüz ve yanıtlar

## Kurulum

```bash
# Sanal ortam oluştur ve aktif et
python3 -m venv venv
source venv/bin/activate

# Bağımlılıkları kur
pip install -r requirements.txt
```

## API Key Ayarı

Proje kök dizininde `.env` dosyası oluşturun:

```
OPENAI_API_KEY=sk-proj-...
```

## Çalıştırma

```bash
source venv/bin/activate
python app.py
```

Tarayıcıda `http://localhost:7860` adresinden erişin.

## Dosya Yapısı

```
├── app.py              # Gradio chatbot arayüzü
├── ai_recommender.py   # OpenAI API entegrasyonu
├── search_engine.py    # DuckDuckGo internet araması
├── config.py           # System prompt ve yapılandırma
├── requirements.txt    # Python bağımlılıkları
├── .env                # API key (git'e eklemeyin)
└── venv/               # Sanal ortam
```

## Teknolojiler

| Teknoloji | Kullanım |
|-----------|----------|
| Gradio 6 | Chatbot arayüzü |
| OpenAI API | GPT-4o-mini ile tatil önerileri |
| ddgs | DuckDuckGo ile güncel kampanya araması |
| python-dotenv | Ortam değişkenleri yönetimi |
