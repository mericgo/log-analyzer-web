# Log Analyzer (Flask + AI + Anomaly Detection)

Basit bir web arayüzü: log dosyası yükle, anomali tespiti yapılsın, grafik ve AI özeti gösterilsin.

## Kurulum
1. Python 3.8+ yüklü olsun.
2. Sanal ortam oluştur (önerilir):
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux / macOS
   venv\Scripts\activate    # Windows
   ```
3. Bağımlılıkları yükle:
   ```bash
   pip install -r requirements.txt
   ```
4. `.env` dosyası oluşturarak OpenAI anahtarını ekleyebilirsin (opsiyonel):
   ```
   OPENAI_API_KEY=sk-...
   ```
5. Uygulamayı çalıştır:
   ```bash
   python app.py
   ```
6. Tarayıcıda `http://127.0.0.1:5000` adresini aç.

## Notlar
- Eğer OpenAI anahtarını `.env` ile eklemezsen, sistem local fallback ile çalışır (AI özet yerine yerel basit özet yazılır).
- `uploads/` klasörüne yüklenen dosyalar kaydedilir.
- Üretim ortamı için güvenlik, ölçeklendirme ve hata yönetimi eklenmelidir.
