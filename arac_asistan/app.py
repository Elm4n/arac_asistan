from knowledge_base import bilgi_cevabi_bul
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from predictor import AracFiyatModeli
from groq import Groq
import os 
from dotenv import load_dotenv

app = Flask(__name__)
app.config['SECRET_KEY'] = 'gizli_anahtar_123'
socketio = SocketIO(app, cors_allowed_origins="*")

# --- GROQ API AYARLARI ---
 
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY bulunamadi")

groq_client = Groq(api_key=GROQ_API_KEY)

print("🤖 ML Modeli yükleniyor, lütfen bekleyin...")
model = AracFiyatModeli(veri_yolu="arac_verisi.csv")

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def test_connect():
    print("🟢 İstemci (Frontend) bağlandı!")

@socketio.on('arac_bilgisi')
def handle_arac_bilgisi(data):
    print(f"📩 Frontend'den gelen veri: {data}")

    try:
        # 0. Aşama: Kullanıcı fiyat tahmini dışında bilgi sorusu sormuş mu?
        soru_metni = str(
            data.get("soru")
            or data.get("message")
            or data.get("query")
            or data.get("text")
            or ""
        ).strip()

        bilgi_cevap = bilgi_cevabi_bul(soru_metni)

        if bilgi_cevap:
            emit('fiyat_tahmini', {
                'fiyat': None,
                'yorum': bilgi_cevap,
                'durum': 'bilgi'
            })
            return

        # 1. Aşama: Matematiksel fiyat tahmini
        tahmini_fiyat = model.tahmin_et(data)
        formatli_fiyat = f"{tahmini_fiyat:,.0f} TL".replace(",", ".")
        print(f"💰 ML Tahmini: {formatli_fiyat}")

        # 2. Aşama: LLM destekli yorum üretme
        prompt = f"""
        Sen profesyonel bir oto ekspertiz ve piyasa analistisin.
        Sistemimizdeki Makine Öğrenmesi (ML) modeli, kullanıcının aracına matematiksel olarak net bir fiyat biçti.
        Senin görevin bu fiyata İTİRAZ ETMEK, yeni bir fiyat önermek veya fiyat aralığı vermek KESİNLİKLE DEĞİLDİR.
        ML modelinin verdiği fiyatı MUTLAK DOĞRU kabul edip, aracın fiziksel durumunu istatistiksel olarak yorumlayacaksın.

        Araç Bilgileri: {data['yil']} model {data['marka']} {data['model']}, {data['km']} kilometrede, {data['yakit']} yakıtlı, {data['vites']} vites.
        Sistemin Belirlediği Değer: {formatli_fiyat}

        Lütfen aşağıdaki kurallara uyarak kullanıcıya 3-4 cümlelik samimi ve uzman bir değerlendirme yaz:
        1. ASLA yeni bir fiyat veya fiyat aralığı telaffuz etme.
        2. Sadece aracın yaşına göre kilometresini analiz et.
        3. Türkiye şartlarında bir aracın yılda ortalama 15.000 km yaptığı varsayımını kullan.
        4. Bu kullanım durumunun motor ve mekanik yorgunluk açısından ne anlama geldiğini açıkla.
        """

        print("🧠 Groq LLM Düşünüyor...")
        chat_completion = groq_client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
        )

        llm_yorumu = chat_completion.choices[0].message.content
        print(f"💬 LLM Yorumu: {llm_yorumu}")

        # 3. Aşama: Sonucu frontend'e gönder
        emit('fiyat_tahmini', {
            'fiyat': formatli_fiyat,
            'yorum': llm_yorumu,
            'durum': 'basarili'
        })

    except Exception as e:
        print(f"❌ Tahmin/LLM Hatası: {str(e)}")
        emit('fiyat_tahmini', {
            'fiyat': 'Hesaplanamadı',
            'yorum': 'İşlem sırasında bir hata oluştu.',
            'durum': 'hata',
            'mesaj': str(e)
        })
        
if __name__ == "__main__":
    print("Adres: http://127.0.0.1:5000")
    socketio.run(app, host="127.0.0.1", port=5000, debug=True, allow_unsafe_werkzeug=True)