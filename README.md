# Video Batch Merger (.avi to .mp4)

Bu Python scripti, bir klasördeki `.avi` uzantılı videoları otomatik olarak bulur ve bunları **5'erli gruplar** halinde birleştirerek modern `.mp4` formatına dönüştürür. 

## 🚀 Özellikler
- **Otomatik Gruplama:** Videoları 5'li setler halinde birleştirir.
- **Format Dönüştürme:** `.avi` dosyalarını daha uyumlu olan `.mp4` formatına çevirir.
- **Bellek Yönetimi:** `moviepy` nesnelerini her işlemden sonra temizleyerek RAM şişmesini önler.
- **Esnek Yol Yönetimi:** Proje dizinindeki `input` klasöründen okuma yapar.

## 🛠️ Kurulum
1. Bu depoyu klonlayın.
2. Gerekli kütüphaneyi yükleyin:
   ```bash
   pip install moviepy