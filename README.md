# Analisis Sentimen Ulasan Google Maps - PLN UP3 Yogyakarta

Proyek ini bertujuan untuk mengikis (*scraping*), membersihkan, dan menganalisis sentimen dari ulasan pengguna Google Maps terhadap **PLN UP3 Yogyakarta**. Analisis ini bermanfaat untuk memahami tingkat kepuasan pelanggan serta mengidentifikasi poin-poin layanan yang memerlukan peningkatan (seperti penanganan pemadaman listrik atau fasilitas SPKLU).

## 📌 Fitur & Alur Proyek
1. **Data Scraping**: Mengambil ulasan secara dinamis menggunakan SerpApi (Google Maps Reviews API).
2. **Data Cleaning & Preprocessing**: Membersihkan teks ulasan, mendeteksi bahasa, dan menyiapkan data untuk analisis.
3. **Sentiment Analysis**: Mengklasifikasikan ulasan menjadi sentimen Positif, Netral, dan Negatif.
4. **Data Visualization**: Menampilkan visualisasi data berupa *word cloud* dan grafik distribusi sentimen untuk analisis lebih lanjut.

## 📁 Struktur Repositori
* `data/`: Berisi dataset mentah hasil scraping hingga data yang telah dibersihkan (`reviews_cleaned.csv`).
* `src/`: Skrip Python (`serpapi-GoogleSearch-pln.py`) yang digunakan untuk proses scraping data ulasan secara otomatis menggunakan pagination token.
* `notebooks/`: Jupyter Notebook (`Sentimen_GMAPS_PLN_Jogja.ipynb`) yang berisi proses *data cleaning*, analisis sentimen, dan visualisasi data.

## 🛠️ Teknologi yang Digunakan
* **Python** (Pandas, NumPy, Re, Matplotlib)
* **SerpApi** (Google Search API)
* **Scikit-Learn** / **VADER / TextBlob** *(Sesuaikan dengan library sentimen yang kamu gunakan di notebook)*
* **WordCloud**