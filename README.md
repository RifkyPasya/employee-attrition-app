# Employee Attrition Prediction App

Aplikasi prediksi pengunduran diri karyawan (*Employee Attrition Prediction*) menggunakan Machine Learning. Aplikasi ini dibuat untuk membantu menganalisis data karyawan dan memprediksi kemungkinan seorang karyawan mengundurkan diri.

## 🛠️ Teknologi yang Digunakan

**Frontend:**
- Vue.js 3
- Vite
- JavaScript

**Backend:**
- Python
- Flask
- Flask-CORS

**Machine Learning:**
- Scikit-learn
- Pandas
- Joblib
- Logistic Regression

## 📁 Struktur Proyek

```text
employee-attrition-app/
├── backend/
│   ├── app.py
│   ├── employee_attrition_model.pkl
│   └── requirements.txt
├── public/
├── src/
│   ├── components/
│   ├── router/
│   └── views/
├── package.json
├── package-lock.json
├── index.html
└── README.md
```

## ⚙️ Instalasi dan Menjalankan Aplikasi

### 1. Persiapan

Pastikan perangkat sudah memiliki:
- [Node.js](https://nodejs.org/)
- [Python](https://www.python.org/)
- [Git](https://git-scm.com/)

### 2. Clone Repository

```bash
git clone https://github.com/RifkyPasya/employee-attrition-app.git
```

Masuk ke folder proyek:

```bash
cd employee-attrition-app
```

### 3. Menjalankan Backend

Buka terminal pertama dan masuk ke folder backend:

```bash
cd backend
```

Buat virtual environment:

```bash
python -m venv venv
```

Aktifkan virtual environment (Windows PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Instal library yang dibutuhkan:

```bash
python -m pip install -r requirements.txt
```

Jalankan backend:

```bash
python app.py
```

Backend akan berjalan di:

```text
http://127.0.0.1:5000
```

### 4. Menjalankan Frontend

Buka terminal kedua di folder utama proyek `employee-attrition-app`.

Instal dependensi frontend:

```bash
npm install
```

Jalankan aplikasi:

```bash
npm run dev
```

Buka alamat lokal yang ditampilkan oleh terminal Vite, biasanya:

```text
http://localhost:5173
```

**Catatan:** Backend harus tetap berjalan selama frontend digunakan agar fitur prediksi dapat berfungsi.

## 🤖 Model Machine Learning

Aplikasi menggunakan algoritma **Logistic Regression** yang telah melalui proses preprocessing dan hyperparameter tuning.

Ringkasan hasil evaluasi model:

| Metrik | Hasil |
|---|---:|
| Accuracy | 74,49% |
| Precision (Yes) | 33% |
| Recall (Yes) | 60% |
| F1-Score (Yes) | 43% |

Model disimpan dalam format `.pkl` menggunakan Joblib dan ditempatkan di folder `backend`.

## 🔍 Fitur Aplikasi

- Dashboard ringkasan data karyawan.
- Visualisasi distribusi status pengunduran diri.
- Informasi dan evaluasi model Machine Learning.
- Prediksi kemungkinan pengunduran diri karyawan.
- Informasi tingkat risiko pengunduran diri.

## 👨‍💻 Repository

Source code aplikasi:
https://github.com/RifkyPasya/employee-attrition-app

https://github.com/RifkyPasya/employee-attrition-app
