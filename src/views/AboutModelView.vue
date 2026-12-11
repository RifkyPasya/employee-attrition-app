
<template>
  <div class="about-page">
    <div class="page-heading">
      <h1>Tentang Model</h1>
      <p>
        Informasi mengenai dataset, algoritma, dan performa model
        Machine Learning yang digunakan untuk memprediksi risiko
        pengunduran diri karyawan.
      </p>
    </div>

    <div class="overview-grid">
      <div class="overview-card">
        <span class="card-label">Jumlah Data</span>
        <h2>1.470</h2>
        <p>Data karyawan</p>
      </div>

      <div class="overview-card">
        <span class="card-label">Algoritma</span>
        <h2>Logistic Regression</h2>
        <p>Metode klasifikasi</p>
      </div>

      <div class="overview-card">
        <span class="card-label">Akurasi Model</span>
        <h2>74,49%</h2>
        <p>Hasil pengujian data</p>
      </div>

      <div class="overview-card">
        <span class="card-label">Recall Attrition</span>
        <h2>60%</h2>
        <p>Karyawan berpotensi mengundurkan diri</p>
      </div>
    </div>

    <div class="content-card">
      <h2>Informasi Dataset</h2>
      <p>
        Model ini menggunakan dataset IBM HR Analytics Employee
        Attrition & Performance yang diperoleh dari Kaggle.
        Dataset berisi informasi karyawan seperti usia, jabatan,
        pendapatan, pengalaman kerja, kepuasan kerja, dan faktor
        lainnya yang berkaitan dengan pengunduran diri.
      </p>

      <div class="info-list">
        <div>
          <span>Sumber Dataset</span>
          <strong>Kaggle - IBM HR Analytics</strong>
        </div>
        <div>
          <span>Jumlah Data</span>
          <strong>1.470 baris</strong>
        </div>
        <div>
          <span>Jumlah Fitur</span>
          <strong>30 fitur</strong>
        </div>
        <div>
          <span>Target Prediksi</span>
          <strong>Attrition (Yes / No)</strong>
        </div>
        <div>
          <span>Pembagian Data</span>
          <strong>80% Training dan 20% Testing</strong>
        </div>
      </div>
    </div>

    <div class="content-card">
      <h2>Algoritma Machine Learning</h2>
      <h3>Logistic Regression</h3>
      <p>
        Logistic Regression merupakan algoritma Machine Learning
        yang digunakan untuk klasifikasi dengan memperkirakan
        probabilitas suatu data termasuk ke dalam kelas tertentu.
        Dalam aplikasi ini, algoritma digunakan untuk memprediksi
        apakah seorang karyawan berpotensi mengundurkan diri atau
        tidak berdasarkan karakteristik dan informasi pekerjaannya.
      </p>

      <div class="info-list">
        <div>
          <span>Parameter C</span>
          <strong>10</strong>
        </div>
        <div>
          <span>Solver</span>
          <strong>liblinear</strong>
        </div>
        <div>
          <span>Penanganan Data Tidak Seimbang</span>
          <strong>Class Weight Balanced</strong>
        </div>
        <div>
          <span>Threshold Prediksi</span>
          <strong>0,5 (50%)</strong>
        </div>
      </div>
    </div>

    <div class="content-card">
      <h2>Evaluasi Model</h2>
      <p>
        Evaluasi dilakukan menggunakan data pengujian sebanyak
        294 data karyawan. Berikut hasil evaluasi model Logistic
        Regression.
      </p>

      <div class="metric-grid">
        <div class="metric-item">
          <span>Akurasi</span>
          <strong>74,49%</strong>
        </div>
        <div class="metric-item">
          <span>Precision (Yes)</span>
          <strong>33%</strong>
        </div>
        <div class="metric-item">
          <span>Recall (Yes)</span>
          <strong>60%</strong>
        </div>
        <div class="metric-item">
          <span>F1-Score (Yes)</span>
          <strong>43%</strong>
        </div>
      </div>

      <div class="note">
        <strong>Catatan:</strong>
        <p>
          Model menggunakan threshold prediksi default sebesar 50%.
          Nilai probabilitas digunakan untuk menentukan klasifikasi
          karyawan ke dalam kategori berpotensi mengundurkan diri
          (Yes) atau tidak berpotensi mengundurkan diri (No).
        </p>
      </div>
    </div>

    <div class="content-card">
      <h2>Cara Kerja Prediksi</h2>

      <div class="process-list">
        <div class="process-item">
          <span class="process-number">01</span>
          <div>
            <h3>Input Data Karyawan</h3>
            <p>Pengguna memasukkan informasi karyawan melalui formulir.</p>
          </div>
        </div>

        <div class="process-item">
          <span class="process-number">02</span>
          <div>
            <h3>Pengolahan Data</h3>
            <p>Backend Flask menerima dan memvalidasi data sebelum diproses model.</p>
          </div>
        </div>

        <div class="process-item">
          <span class="process-number">03</span>
          <div>
            <h3>Proses Prediksi</h3>
            <p>
              Model Logistic Regression memproses data karyawan
              untuk menghasilkan probabilitas pengunduran diri
              dan menentukan hasil klasifikasi.
            </p>
          </div>
        </div>

        <div class="process-item">
          <span class="process-number">04</span>
          <div>
            <h3>Hasil Prediksi</h3>
            <p>Aplikasi menampilkan klasifikasi dan persentase risiko karyawan.</p>
          </div>
        </div>
      </div>
    </div>

    <div class="disclaimer">
      <strong>Catatan Penggunaan Model</strong>
      <p>
        Hasil prediksi merupakan estimasi berdasarkan pola pada dataset,
        bukan kepastian bahwa seorang karyawan akan mengundurkan diri.
        Hasil ini sebaiknya digunakan sebagai bahan pertimbangan awal
        bagi pihak HR dan bukan sebagai satu-satunya dasar pengambilan
        keputusan terkait karyawan.
      </p>
    </div>
  </div>
</template>

<style scoped>
.about-page {
  padding: 40px;
}

.page-heading h1 {
  font-size: 26px;
  margin-bottom: 10px;
}

.page-heading p {
  color: #858A86;
  font-size: 14px;
  line-height: 1.6;
  max-width: 750px;
}

.overview-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
  margin-top: 30px;
}

.overview-card,
.content-card {
  background: #FFFFFF;
  border: 1px solid #E1E7E3;
  border-radius: 12px;
  padding: 24px;
}

.card-label,
.info-list span,
.metric-item span {
  color: #858A86;
  font-size: 12px;
}

.overview-card h2 {
  color: #24594C;
  font-size: 23px;
  margin: 12px 0 6px;
}

.overview-card p {
  color: #858A86;
  font-size: 12px;
  line-height: 1.5;
}

.content-card {
  margin-top: 22px;
}

.content-card h2 {
  font-size: 18px;
  margin-bottom: 14px;
}

.content-card h3 {
  color: #24594C;
  font-size: 15px;
  margin-bottom: 10px;
}

.content-card > p {
  color: #69736D;
  font-size: 13px;
  line-height: 1.8;
}

.info-list {
  margin-top: 20px;
}

.info-list div {
  display: flex;
  justify-content: space-between;
  gap: 20px;
  padding: 14px 0;
  border-bottom: 1px solid #E1E7E3;
}

.info-list div:last-child {
  border-bottom: none;
}

.info-list strong {
  font-size: 12px;
  color: #26352F;
  text-align: right;
}

.metric-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 14px;
  margin-top: 22px;
}

.metric-item {
  background: #F4F6F2;
  padding: 18px;
  border-radius: 9px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.metric-item strong {
  color: #24594C;
  font-size: 22px;
}

.note {
  margin-top: 22px;
  padding: 18px;
  background: #F4F6F2;
  border-radius: 9px;
}

.note strong {
  color: #24594C;
  font-size: 13px;
}

.note p,
.disclaimer p {
  color: #69736D;
  font-size: 12px;
  line-height: 1.7;
  margin-top: 8px;
}

.process-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
  margin-top: 22px;
}

.process-item {
  display: flex;
  align-items: flex-start;
  gap: 16px;
}

.process-number {
  background: #EAF1ED;
  color: #24594C;
  font-size: 13px;
  font-weight: 700;
  padding: 10px;
  border-radius: 8px;
}

.process-item h3 {
  margin: 0 0 5px;
}

.process-item p {
  color: #858A86;
  font-size: 12px;
  line-height: 1.6;
}

.disclaimer {
  margin-top: 22px;
  padding: 22px;
  background: #EAF1ED;
  border-radius: 10px;
}

.disclaimer strong {
  color: #24594C;
  font-size: 14px;
}

@media (max-width: 900px) {
  .overview-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .metric-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 600px) {
  .about-page {
    padding: 22px;
  }

  .overview-grid,
  .metric-grid {
    grid-template-columns: 1fr;
  }

  .content-card {
    padding: 20px;
  }

  .info-list div {
    flex-direction: column;
    gap: 6px;
  }

  .info-list strong {
    text-align: left;
  }
}
</style>
