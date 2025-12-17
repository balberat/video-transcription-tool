# Video YouTube Speech-to-Text Web Application

Bu proje, bir YouTube videosundaki konuşmaları otomatik olarak metne dönüştüren (Speech-to-Text) bir web uygulamasıdır. Uygulama, FastAPI backend, Hugging Face Whisper modeli ve HTML + TailwindCSS frontend kullanılarak geliştirilmiştir.

Projenin amacı, hazır bir yapay zeka modelini gerçek bir web uygulaması içerisinde entegre ederek uçtan uca çalışan, Docker ile paketlenmiş bir sistem ortaya koymaktır.

## Demo
![Demo](demo.gif)

## Kullanma

Bu projeyi kullanmak için çalıştırın

```bash
  docker run -p 8000:8000 balberat/video-transcription-tool
```

```http
  http://localhost:8000 frontendin yayınlanacağı aders.
```

  
## Özellikler
- YouTube video linki ile ses indirime
- Video sesinin otomatik çıkarılması (yt-dlp + ffmpeg)
- OpenAI Whisper modeli ile Speech-to-Text
- Zaman damgalı altyazı (segment) üretimi
- Metni tek tıkla kopyalama
- Web arayüz
- Docker & Docker Compose ile tek komutla çalıştırma
- Model build aşamasında indirilir

## Kullanılan Teknolojiler
### Backend
- Python 3.11
- FastAPI
- Uvicorn
- Hugging Face Transformers
- OpenAI Whisper (whisper-small)
- yt-dlp
- ffmpeg

### Frontend
- HTML
- TailwindCSS
- Vanilla JavaScript

### DevOps
- Docker
- Docker Compose
## API Kullanımı

API kullanım dökümantasyonu FAST API paketinin sunduğu dökümantasyonla http://localhost:8000/docs altında mevcuttur.

#### YouTube videosundaki konuşmaları metne dönüştür

```http
  POST /transcribe
```

| Parametre | Tip     | Açıklama                |
| :-------- | :------- | :------------------------- |
| `youtube_url` | `string` | **Gerekli**. Video Url'iniz. |

YouTube videosundaki konuşmaları metne dönüştürür.


#### Örnek Request
```http
{
  "youtube_url": "https://www.youtube.com/watch?v=XXXX"
}
```
#### Örnek Response
```http
{
  "full_text": "Tüm konuşmanın metni...",
  "segments": [
    {
      "start": 0.0,
      "end": 2.4,
      "text": "Merhaba arkadaşlar"
    },
    {
      "start": 2.4,
      "end": 5.8,
      "text": "Bugün size bir projeden bahsedeceğim"
    }
  ]
}
```
## Docker Yapısı

- ffmpeg container içinde kurulu
- Whisper modeli Docker build aşamasında indirilir
- Hugging Face cache Docker image içine dahil edilir
- Runtime sırasında internet bağlantısına gerek kalmaz

## Model Bilgisi

- Model: openai/whisper-small
- Framework: Hugging Face Transformers
- Çalışma Modu: CPU
- Zaman damgalı (timestamp) altyazı üretimi desteklenir
- Daha büyük modeller (whisper-large) değiştirilebilir.

## Proje Amacı

Bu proje kapsamında:
Hazır bir üretken yapay zeka modeli incelenmiş, model, gerçek dünya problemine entegre edilmiş, web tabanlı kullanıcı arayüzü geliştirilmiş ve Docker ile taşınabilir bir sistem haline getirilmiştir

  
## Geliştirici

- Berat Talha Bal - [@balberat](https://www.github.com/balberat) - Bilgisayar Mühendisi - Üretken Yapay Zeka Modelleri
  
## Yasal Uyarı
Bu proje yalnızca eğitim ve araştırma amaçlıdır.

Uygulama, herhangi bir video veya ses içeriğini depolamaz, yeniden dağıtamaz veya barındıramaz.
Ses akışları geçici olarak işlenir ve transkripsiyonun ardından hemen silinir.

Kullanıcılar, YouTube'un Hizmet Şartları'na uygun olarak sağlanan içeriği işleme hakkına sahip olduklarından emin olmakla sorumludur.