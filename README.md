# 📊 Enterprise Sales Intelligence & Decision Support System

Bir şirketin ham satış verilerini simüle eden, temizleyen, gelişmiş analizler yapan ve sonuçları hem terminal hem de Excel üzerinden raporlayan modüler bir karar destek sistemidir. Veri bilimi iş akışlarını **(ETL — Extract, Transform, Load)** ve iş zekası **(Business Intelligence)** prensiplerini kapsar.

---

## 🚀 Özellikler

| Özellik | Açıklama |
|---|---|
| 🏭 Otomatik Veri Üretimi | 1000 kayıtlık gerçekçi sentetik satış verisi üretir |
| 🧹 Gelişmiş Veri Temizleme | Eksik değerler ve aykırı değerler bilimsel yöntemlerle işlenir |
| 📈 Performans Matrisi | Satış verileri normalize edilerek 0–100 arası performans skoru üretilir |
| ⚠️ Risk Analizi | Belirlenen limitin altında kalan şehirler "riskli" olarak işaretlenir |
| 📋 Yönetici Raporu | KPI'lar, en iyi/kötü performans bilgileri terminal çıktısı olarak sunulur |
| 📁 Excel Raporu | Tüm analiz sonuçları otomatik olarak çok sayfalı Excel dosyasına aktarılır |

---

## 🗂️ Proje Yapısı

```
enterprise_sales_system/
│
├── data_generator.py    # Ham veri simülasyonu
├── preprocessing.py     # Veri temizleme ve standardizasyon
├── analytics.py         # Normalizasyon ve iş mantığı (business logic)
├── reporting.py         # KPI hesaplamaları, yönetici raporu ve Excel çıktısı
└── main.py              # Tüm sistem akışını yöneten ana motor
```

---

## 🔄 Sistem Akışı

```
data_generator.py
      │
      ▼
  Ham Veri (1000 kayıt)
      │
      ▼
preprocessing.py
  ├── fill_missing_values()    → Mean Imputation ile NaN doldurma
  ├── remove_outliers()        → IQR yöntemi ile aykırı değer temizleme
  ├── standardize_text()       → City, Product, Month sütunları normalize edilir
  └── add_tax_column()         → %18 KDV ile AmountWithTax sütunu eklenir
      │
      ▼
analytics.py
  ├── create_performance_matrix()    → 0–100 performans skoru
  ├── analyze_city_sales()           → Şehir bazlı satış analizi
  ├── analyze_product_sales()        → Ürün bazlı satış analizi
  ├── analyze_monthly_sales()        → Aylık satış analizi
  └── monthly_product_performance()  → Aylık en iyi / en kötü ürün
      │
      ▼
reporting.py
  ├── manager_report()           → Terminal yönetici raporu
  └── export_report_to_excel()   → Excel dosyası (5 sayfa)
```

---

## 📊 Raporlama Detayları

### Terminal Yönetici Raporu

`manager_report()` fonksiyonu aşağıdaki bölümleri içerir:

- **📦 Genel Bilgiler** — Toplam satış tutarı, satış adedi, ortalama satış
- **🏆 En İyiler (Champions)** — En iyi şehir, ürün ve ay
- **📉 Dikkat Gerektirenler** — En kötü şehir, ürün ve ay
- **⚠️ Risk Analizi** — `RISK_LIMIT = 45.000 ₺` altında kalan şehirler
- **👤 Müşteri İçgörüleri** — Tekil müşteri sayısı, ARPU (kullanıcı başı ortalama gelir)
- **💰 Vergi Özeti** — KDV hariç / dahil toplam tutar ve ödenecek vergi
- **📅 Aylık Ürün Performansı** — Her ay için en çok ve en az satan ürün

### Excel Raporu (`Sales_Analysis_Report.xlsx`)

| Sayfa | İçerik |
|---|---|
| `Main_Data_Performance` | Ham veri + performans skoru |
| `City_Analysis` | Şehir bazlı toplam, ortalama ve satış adedi |
| `Product_Analysis` | Ürün bazlı toplam, ortalama ve satış adedi |
| `Monthly_Trend` | Aylık toplam, ortalama ve satış adedi |
| `Monthly_Best_Worst` | Her ay için en iyi ve en kötü ürün |

---

## 🛠️ Teknik Kararlar ve Mimari

### NumPy ve Pandas Birlikteliği
- **Pandas** — Veri ingestion, eksik veri yönetimi ve `merge`, `groupby` gibi ilişkisel operasyonlar
- **NumPy** — Vektörize operasyonlar için tercih edildi; `create_performance_matrix` fonksiyonunda hesaplamalar NumPy dizileri üzerinden yapılarak hız optimize edildi

### Veri Temizleme Stratejileri
- **Eksik Veriler** — Satış rakamlarındaki eksiklikler **Mean Imputation** (ortalama atama) yöntemiyle doldurulur
- **Aykırı Değerler** — **IQR (Interquartile Range)** yöntemiyle müşteri ID'lerindeki hatalı sapmalar tespit edilerek temizlenir

### Modüler Mimari (Separation of Concerns)
Her modül yalnızca tek bir sorumluluğa sahiptir; bu sayede kod okunabilir, test edilebilir ve genişletilebilir bir yapı sunar.

---

## 📦 Veri Seti Özellikleri

```
Kayıt Sayısı  : 1.000
Sütunlar      : CustomerID, Product, City, SalesAmount, Month
Ürün Sayısı   : 20 (Laptop, Smartphone, Tablet, ...)
Şehir Sayısı  : 21 (Ankara, İstanbul, İzmir, ...)
Ay Sayısı     : 12
Fiyat Aralığı : $50 – $2.000
Eksik Değer   : ~50 adet (rastgele NaN)
Aykırı Değer  : ~20 adet (CustomerID x50 ile)
```

---

## 🧰 Kullanılan Teknolojiler

- **Python 3.8+**
- **NumPy** — Vektörize hesaplamalar
- **Pandas** — Veri manipülasyonu ve analiz
- **openpyxl** — Excel dosyası oluşturma ve yazma

---

## ⚙️ Kurulum ve Çalıştırma

**1. Repoyu klonlayın:**
```bash
git clone https://github.com/HasanKahriman/enterprise-sales-intelligence.git
cd enterprise-sales-intelligence
```

**2. Gerekli kütüphaneleri yükleyin:**
```bash
pip install pandas numpy openpyxl
```

**3. Sistemi başlatın:**
```bash
python main.py
```

---

## 📝 Kapsanan Python Konuları

**Python Core**
`str` · `list` · `dict` · `functions` · `for/while` · `try/except` · `if/else` · `scope` · `round`

**NumPy**
`arange` · `random.uniform` · `random.choice` · `min/max` · `indexing` · `slicing` · `vektörizasyon`

**Pandas**
`Series` · `DataFrame` · `groupby` · `agg` · `merge` · `fillna` · `head` · `info` · `nunique` · `idxmax/idxmin`

**Raporlama**
`openpyxl` · `ExcelWriter` · çok sayfalı Excel otomasyonu

---

## 👨‍💻 Yazar

**Hasan Kahriman** — Bilgisayar Mühendisliği Öğrencisi

GitHub: [@HasanKahriman](https://github.com/HasanKahriman)
