
<template>
  <section class="content">
    <div class="heading">
      <h1>Dashboard</h1>
      <p>
        Ringkasan analisis data karyawan dan performa model
        prediksi pengunduran diri.
      </p>
    </div>

    <!-- Statistik -->
    <div class="stats">
      <div class="stat-card">
        <div class="stat-icon">01</div>
        <p>Total Data Karyawan</p>
        <h2>1.470</h2>
        <span>Data pada dataset</span>
      </div>

      <div class="stat-card">
        <div class="stat-icon">02</div>
        <p>Berpotensi Resign</p>
        <h2>237</h2>
        <span>16,12% dari dataset</span>
      </div>

      <div class="stat-card">
        <div class="stat-icon">03</div>
        <p>Tidak Berpotensi Resign</p>
        <h2>1.233</h2>
        <span>83,88% dari dataset</span>
      </div>

      <div class="stat-card">
        <div class="stat-icon">04</div>
        <p>Akurasi Model</p>
        <h2>74,49%</h2>
        <span>Logistic Regression</span>
      </div>
    </div>

    <!-- Distribusi dan Performa -->
    <div class="analysis-grid">
      <div class="panel">
        <div class="panel-heading">
          <h2>Distribusi Attrition</h2>
          <p>Perbandingan status pengunduran diri karyawan.</p>
        </div>

        <div class="chart-total">
          <h3>1.470</h3>
          <span>Total Karyawan</span>
        </div>

        <div class="distribution-bar">
          <div class="bar-no"></div>
          <div class="bar-yes"></div>
        </div>

        <div class="legend">
          <div class="legend-item">
            <span class="legend-color no"></span>
            <div>
              <p>Tidak Resign</p>
              <h3>1.233 <span>(83,88%)</span></h3>
            </div>
          </div>

          <div class="legend-item">
            <span class="legend-color yes"></span>
            <div>
              <p>Resign</p>
              <h3>237 <span>(16,12%)</span></h3>
            </div>
          </div>
        </div>

        <div class="chart-note">
          Mayoritas karyawan dalam dataset tidak mengalami
          pengunduran diri.
        </div>
      </div>

      <div class="panel">
        <div class="panel-heading">
          <h2>Performa Model</h2>
          <p>Hasil evaluasi pada data pengujian.</p>
        </div>

        <div class="metric-list">
          <div class="metric-item">
            <div class="metric-info">
              <span>Accuracy</span>
              <strong>74,49%</strong>
            </div>
            <div class="metric-track">
              <div class="metric-fill accuracy"></div>
            </div>
          </div>

          <div class="metric-item">
            <div class="metric-info">
              <span>Precision (Resign)</span>
              <strong>33%</strong>
            </div>
            <div class="metric-track">
              <div class="metric-fill precision"></div>
            </div>
          </div>

          <div class="metric-item">
            <div class="metric-info">
              <span>Recall (Resign)</span>
              <strong>60%</strong>
            </div>
            <div class="metric-track">
              <div class="metric-fill recall"></div>
            </div>
          </div>

          <div class="metric-item">
            <div class="metric-info">
              <span>F1-Score (Resign)</span>
              <strong>43%</strong>
            </div>
            <div class="metric-track">
              <div class="metric-fill f1"></div>
            </div>
          </div>
        </div>

        <div class="chart-note">
          Recall 60% berarti model berhasil mendeteksi 60%
          dari karyawan yang benar-benar resign pada data pengujian.
        </div>
      </div>
    </div>

    <!-- Fitur Paling Berpengaruh -->
    <div class="factor-section">
      <div class="section-heading">
        <h2>Fitur yang Paling Berpengaruh</h2>
        <p>
          Lima fitur dengan nilai koefisien absolut terbesar
          berdasarkan model Logistic Regression.
        </p>
      </div>

      <div class="panel feature-panel">
        <div class="feature-list">

          <!-- Research Director -->
          <div class="feature-item">
            <div class="feature-info">
              <div>
                <h3>Research Director</h3>
                <span>Job Role</span>
              </div>
              <strong>-2,5535</strong>
            </div>
            <div class="feature-track">
              <div
                class="feature-fill negative"
                style="width: 100%"
              ></div>
            </div>
          </div>

          <!-- Human Resources Job Role -->
          <div class="feature-item">
            <div class="feature-info">
              <div>
                <h3>Human Resources</h3>
                <span>Job Role</span>
              </div>
              <strong>1,8291</strong>
            </div>
            <div class="feature-track">
              <div
                class="feature-fill positive"
                style="width: 71.63%"
              ></div>
            </div>
          </div>

          <!-- Sales Representative -->
          <div class="feature-item">
            <div class="feature-info">
              <div>
                <h3>Sales Representative</h3>
                <span>Job Role</span>
              </div>
              <strong>1,5599</strong>
            </div>
            <div class="feature-track">
              <div
                class="feature-fill positive"
                style="width: 61.09%"
              ></div>
            </div>
          </div>

          <!-- Human Resources Department -->
          <div class="feature-item">
            <div class="feature-info">
              <div>
                <h3>Human Resources</h3>
                <span>Department</span>
              </div>
              <strong>-1,2732</strong>
            </div>
            <div class="feature-track">
              <div
                class="feature-fill negative"
                style="width: 49.86%"
              ></div>
            </div>
          </div>

          <!-- Laboratory Technician -->
          <div class="feature-item">
            <div class="feature-info">
              <div>
                <h3>Laboratory Technician</h3>
                <span>Job Role</span>
              </div>
              <strong>1,2153</strong>
            </div>
            <div class="feature-track">
              <div
                class="feature-fill positive"
                style="width: 47.59%"
              ></div>
            </div>
          </div>

        </div>

        <div class="chart-note">
          Koefisien positif menunjukkan hubungan dengan prediksi
          pengunduran diri, sedangkan koefisien negatif menunjukkan
          hubungan dengan prediksi tidak mengundurkan diri.
          Panjang batang menunjukkan perbandingan nilai absolut
          koefisien, bukan persentase kemungkinan resign.
        </div>
      </div>
    </div>

    <!-- Akses Cepat -->
    <div class="welcome-card">
      <div>
        <span class="welcome-label">EMPLOYEE ATTRITION PREDICTION</span>
        <h2>Mulai Analisis Karyawan</h2>
        <p>
          Masukkan informasi karyawan untuk mengetahui estimasi
          risiko pengunduran diri berdasarkan model Machine Learning.
        </p>
      </div>

      <RouterLink to="/prediction">
        Mulai Prediksi <span>→</span>
      </RouterLink>
    </div>

    <!-- Disclaimer -->
    <div class="disclaimer">
      <span>ⓘ</span>
      <p>
        Data statistik berasal dari dataset IBM HR Analytics.
        Analisis faktor menunjukkan hubungan dalam data, bukan
        bukti sebab-akibat. Hasil prediksi merupakan estimasi,
        bukan kepastian pengunduran diri.
      </p>
    </div>
  </section>
</template>

<style scoped>
.content {
  padding: 35px 40px;
  max-width: 1600px;
  margin: 0 auto;
}

/* Heading */
.heading h1 {
  font-size: 26px;
  margin-bottom: 9px;
  color: #26352F;
}

.heading p,
.panel-heading p {
  color: #858A86;
  font-size: 12px;
  line-height: 1.6;
}

/* Statistik */
.stats {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
  margin-top: 30px;
}

.stat-card {
  background: #FFFFFF;
  border: 1px solid #E1E7E3;
  border-radius: 12px;
  padding: 20px;
  transition: transform 0.2s, box-shadow 0.2s;
}

.stat-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 5px 18px rgba(36, 89, 76, 0.07);
}

.stat-icon {
  width: 34px;
  height: 34px;
  border-radius: 9px;
  background: #EAF1ED;
  color: #24594C;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 700;
  margin-bottom: 15px;
}

.stat-card p {
  color: #858A86;
  font-size: 13px;
  margin-bottom: 9px;
}

.stat-card h2 {
  color: #24594C;
  font-size: 25px;
  margin-bottom: 7px;
}

.stat-card span {
  color: #858A86;
  font-size: 11px;
}

/* Panel analisis */
.analysis-grid {
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: 20px;
  margin-top: 25px;
}

.panel {
  background: #FFFFFF;
  border: 1px solid #E1E7E3;
  border-radius: 12px;
  padding: 25px;
  min-width: 0;
}

.panel-heading {
  margin-bottom: 25px;
}

.panel-heading h2 {
  font-size: 17px;
  color: #26352F;
  margin-bottom: 7px;
}

/* Distribusi */
.chart-total {
  margin-bottom: 20px;
}

.chart-total h3 {
  font-size: 25px;
  color: #24594C;
  margin-bottom: 5px;
}

.chart-total span {
  color: #858A86;
  font-size: 12px;
}

.distribution-bar {
  width: 100%;
  height: 15px;
  display: flex;
  overflow: hidden;
  border-radius: 20px;
}

.bar-no {
  width: 83.88%;
  background: #24594C;
}

.bar-yes {
  width: 16.12%;
  background: #E7A77E;
}

.legend {
  display: flex;
  justify-content: space-between;
  gap: 15px;
  margin-top: 25px;
}

.legend-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
}

.legend-color {
  width: 11px;
  height: 11px;
  border-radius: 3px;
  margin-top: 4px;
  flex-shrink: 0;
}

.legend-color.no {
  background: #24594C;
}

.legend-color.yes {
  background: #E7A77E;
}

.legend-item p {
  font-size: 12px;
  color: #858A86;
  margin-bottom: 7px;
}

.legend-item h3 {
  font-size: 16px;
  color: #26352F;
}

.legend-item h3 span {
  color: #858A86;
  font-size: 11px;
  font-weight: 400;
}

.chart-note {
  margin-top: 24px;
  padding: 13px;
  border-radius: 8px;
  background: #F4F6F2;
  color: #69756E;
  font-size: 11px;
  line-height: 1.7;
}

/* Performa Model */
.metric-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.metric-info {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 9px;
}

.metric-info span {
  font-size: 12px;
  color: #69756E;
}

.metric-info strong {
  font-size: 12px;
  color: #24594C;
  white-space: nowrap;
}

.metric-track {
  height: 8px;
  background: #EAF1ED;
  border-radius: 20px;
  overflow: hidden;
}

.metric-fill {
  height: 100%;
  background: #24594C;
  border-radius: 20px;
}

.metric-fill.accuracy {
  width: 74.49%;
}

.metric-fill.precision {
  width: 33%;
}

.metric-fill.recall {
  width: 60%;
}

.metric-fill.f1 {
  width: 43%;
}

/* Fitur Paling Berpengaruh */
.factor-section {
  margin-top: 35px;
}

.section-heading {
  margin-bottom: 20px;
}

.section-heading h2 {
  font-size: 19px;
  color: #26352F;
  margin-bottom: 8px;
}

.section-heading p {
  font-size: 12px;
  color: #858A86;
  line-height: 1.6;
}

.feature-panel {
  padding: 25px;
}

.feature-list {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.feature-item {
  width: 100%;
}

.feature-info {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 10px;
}

.feature-info h3 {
  color: #26352F;
  font-size: 13px;
  margin-bottom: 5px;
}

.feature-info span {
  color: #858A86;
  font-size: 11px;
}

.feature-info strong {
  color: #24594C;
  font-size: 13px;
  white-space: nowrap;
}

.feature-track {
  height: 9px;
  width: 100%;
  background: #EAF1ED;
  border-radius: 20px;
  overflow: hidden;
}

.feature-fill {
  height: 100%;
  border-radius: 20px;
}

.feature-fill.positive {
  background: #24594C;
}

.feature-fill.negative {
  background: #E7A77E;
}

/* Akses cepat */
.welcome-card {
  margin-top: 30px;
  padding: 28px 30px;
  background: #24594C;
  color: #FFFFFF;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 25px;
}

.welcome-label {
  font-size: 10px;
  letter-spacing: 1px;
  color: #C5D9CE;
}

.welcome-card h2 {
  font-size: 21px;
  margin: 10px 0;
}

.welcome-card p {
  color: #E0EBE5;
  font-size: 13px;
  line-height: 1.7;
  max-width: 570px;
}

.welcome-card a {
  text-decoration: none;
  background: #FFFFFF;
  color: #24594C;
  border-radius: 8px;
  padding: 13px 19px;
  font-size: 13px;
  font-weight: 600;
  white-space: nowrap;
  transition: background 0.2s;
}

.welcome-card a:hover {
  background: #EAF1ED;
}

.welcome-card a span {
  margin-left: 8px;
}

/* Disclaimer */
.disclaimer {
  display: flex;
  gap: 9px;
  align-items: flex-start;
  margin-top: 17px;
  color: #858A86;
}

.disclaimer span {
  font-size: 14px;
}

.disclaimer p {
  font-size: 11px;
  line-height: 1.6;
}

/* Responsive */
@media (max-width: 1200px) {
  .analysis-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 900px) {
  .stats {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 800px) {
  .content {
    padding: 25px;
  }
}

@media (max-width: 550px) {
  .stats {
    grid-template-columns: 1fr;
  }

  .legend {
    flex-direction: column;
  }

  .welcome-card {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
