
<template>
  <div class="prediction-page">
    <div class="page-heading">
      <h1>Prediksi Risiko Karyawan</h1>
      <p>
        Masukkan informasi karyawan untuk mengetahui potensi
        pengunduran diri berdasarkan model Machine Learning.
      </p>
    </div>

    <div class="form-card">
      <h2>Informasi Karyawan</h2>
      <p class="description">
        Lengkapi seluruh data berikut untuk melakukan prediksi.
      </p>

      <form @submit.prevent="predict">
        <div
          v-for="group in fieldGroups"
          :key="group.title"
          class="form-section"
        >
          <h3>{{ group.title }}</h3>

          <div class="form-grid">
            <div
              v-for="field in group.fields"
              :key="field.name"
              class="field"
            >
              <label :for="field.name">{{ field.label }}</label>

              <small class="dataset-label">
                Dataset: {{ field.name }}
              </small>

              <select
                v-if="field.options"
                :id="field.name"
                v-model="form[field.name]"
                required
              >
                <option disabled value="">Pilih {{ field.label }}</option>
                <option
                  v-for="option in field.options"
                  :key="option.value"
                  :value="option.value"
                >
                  {{ option.label }}
                </option>
              </select>

              <input
                v-else
                :id="field.name"
                v-model.number="form[field.name]"
                type="number"
                :min="field.min"
                :max="field.max"
                step="1"
                required
              />

              <small v-if="!field.options" class="field-hint">
                Rentang: {{ field.min }} – {{ field.max }}
              </small>
            </div>
          </div>
        </div>

        <button type="submit" :disabled="loading">
          {{ loading ? 'Memproses...' : 'Prediksi Sekarang' }}
        </button>
      </form>

      <div v-if="result" class="result">
        <h3>Hasil Prediksi</h3>
        <p>{{ result }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'

const form = reactive({
  Age: 30,
  BusinessTravel: 'Travel_Rarely',
  DailyRate: 800,
  Department: 'Research & Development',
  DistanceFromHome: 5,
  Education: 3,
  EducationField: 'Life Sciences',
  EnvironmentSatisfaction: 3,
  Gender: 'Male',
  HourlyRate: 65,
  JobInvolvement: 3,
  JobLevel: 2,
  JobRole: 'Research Scientist',
  JobSatisfaction: 3,
  MaritalStatus: 'Single',
  MonthlyIncome: 5000,
  MonthlyRate: 14000,
  NumCompaniesWorked: 2,
  OverTime: 'No',
  PercentSalaryHike: 14,
  PerformanceRating: 3,
  RelationshipSatisfaction: 3,
  StockOptionLevel: 1,
  TotalWorkingYears: 8,
  TrainingTimesLastYear: 3,
  WorkLifeBalance: 3,
  YearsAtCompany: 3,
  YearsInCurrentRole: 2,
  YearsSinceLastPromotion: 1,
  YearsWithCurrManager: 2
})

const fieldGroups = [
  {
    title: '1. Informasi Pribadi',
    fields: [
      { name: 'Age', label: 'Usia', min: 18, max: 60 },
      {
        name: 'Gender',
        label: 'Jenis Kelamin',
        options: [
          { value: 'Male', label: 'Laki-laki' },
          { value: 'Female', label: 'Perempuan' }
        ]
      },
      {
        name: 'MaritalStatus',
        label: 'Status Pernikahan',
        options: [
          { value: 'Single', label: 'Belum Menikah' },
          { value: 'Married', label: 'Menikah' },
          { value: 'Divorced', label: 'Bercerai' }
        ]
      },
      {
        name: 'Education',
        label: 'Tingkat Pendidikan',
        options: [
          { value: 1, label: '1 - Di bawah perguruan tinggi' },
          { value: 2, label: '2 - Diploma' },
          { value: 3, label: '3 - Sarjana' },
          { value: 4, label: '4 - Magister' },
          { value: 5, label: '5 - Doktor' }
        ]
      },
      {
        name: 'EducationField',
        label: 'Bidang Pendidikan',
        options: [
          { value: 'Life Sciences', label: 'Life Sciences' },
          { value: 'Medical', label: 'Medical' },
          { value: 'Marketing', label: 'Marketing' },
          { value: 'Technical Degree', label: 'Technical Degree' },
          { value: 'Other', label: 'Other' },
          { value: 'Human Resources', label: 'Human Resources' }
        ]
      }
    ]
  },
  {
    title: '2. Informasi Pekerjaan',
    fields: [
      {
        name: 'Department',
        label: 'Departemen',
        options: [
          { value: 'Sales', label: 'Sales' },
          { value: 'Research & Development', label: 'Research & Development' },
          { value: 'Human Resources', label: 'Human Resources' }
        ]
      },
      {
        name: 'JobRole',
        label: 'Jabatan',
        options: [
          { value: 'Healthcare Representative', label: 'Healthcare Representative' },
          { value: 'Human Resources', label: 'Human Resources' },
          { value: 'Laboratory Technician', label: 'Laboratory Technician' },
          { value: 'Manager', label: 'Manager' },
          { value: 'Manufacturing Director', label: 'Manufacturing Director' },
          { value: 'Research Director', label: 'Research Director' },
          { value: 'Research Scientist', label: 'Research Scientist' },
          { value: 'Sales Executive', label: 'Sales Executive' },
          { value: 'Sales Representative', label: 'Sales Representative' }
        ]
      },
      {
        name: 'BusinessTravel',
        label: 'Frekuensi Perjalanan Dinas',
        options: [
          { value: 'Non-Travel', label: 'Tidak Pernah' },
          { value: 'Travel_Rarely', label: 'Jarang' },
          { value: 'Travel_Frequently', label: 'Sering' }
        ]
      },
      { name: 'DailyRate', label: 'Tarif Harian', min: 102, max: 1499 },
      { name: 'HourlyRate', label: 'Tarif Per Jam', min: 30, max: 100 },
      { name: 'MonthlyIncome', label: 'Pendapatan Bulanan', min: 1009, max: 19999 },
      { name: 'MonthlyRate', label: 'Tarif Bulanan', min: 2094, max: 26999 },
      { name: 'DistanceFromHome', label: 'Jarak Rumah ke Kantor', min: 1, max: 29 },
      { name: 'JobLevel', label: 'Tingkat Jabatan', min: 1, max: 5 },
      { name: 'NumCompaniesWorked', label: 'Jumlah Perusahaan Sebelumnya', min: 0, max: 9 },
      { name: 'PercentSalaryHike', label: 'Persentase Kenaikan Gaji', min: 11, max: 25 },
      {
        name: 'PerformanceRating',
        label: 'Penilaian Kinerja',
        options: [
          { value: 3, label: '3 - Baik' },
          { value: 4, label: '4 - Sangat Baik' }
        ]
      }
    ]
  },
  {
    title: '3. Kepuasan dan Lingkungan Kerja',
    fields: [
      {
        name: 'EnvironmentSatisfaction',
        label: 'Kepuasan Lingkungan Kerja',
        options: [
          { value: 1, label: '1 - Rendah' },
          { value: 2, label: '2 - Sedang' },
          { value: 3, label: '3 - Tinggi' },
          { value: 4, label: '4 - Sangat Tinggi' }
        ]
      },
      {
        name: 'JobSatisfaction',
        label: 'Kepuasan Kerja',
        options: [
          { value: 1, label: '1 - Rendah' },
          { value: 2, label: '2 - Sedang' },
          { value: 3, label: '3 - Tinggi' },
          { value: 4, label: '4 - Sangat Tinggi' }
        ]
      },
      {
        name: 'JobInvolvement',
        label: 'Keterlibatan dalam Pekerjaan',
        options: [
          { value: 1, label: '1 - Rendah' },
          { value: 2, label: '2 - Sedang' },
          { value: 3, label: '3 - Tinggi' },
          { value: 4, label: '4 - Sangat Tinggi' }
        ]
      },
      {
        name: 'RelationshipSatisfaction',
        label: 'Kepuasan Hubungan Kerja',
        options: [
          { value: 1, label: '1 - Rendah' },
          { value: 2, label: '2 - Sedang' },
          { value: 3, label: '3 - Tinggi' },
          { value: 4, label: '4 - Sangat Tinggi' }
        ]
      },
      {
        name: 'WorkLifeBalance',
        label: 'Keseimbangan Kehidupan dan Kerja',
        options: [
          { value: 1, label: '1 - Buruk' },
          { value: 2, label: '2 - Cukup' },
          { value: 3, label: '3 - Baik' },
          { value: 4, label: '4 - Sangat Baik' }
        ]
      },
      {
        name: 'OverTime',
        label: 'Lembur',
        options: [
          { value: 'Yes', label: 'Ya' },
          { value: 'No', label: 'Tidak' }
        ]
      },
      {
        name: 'StockOptionLevel',
        label: 'Tingkat Kepemilikan Saham',
        options: [
          { value: 0, label: '0' },
          { value: 1, label: '1' },
          { value: 2, label: '2' },
          { value: 3, label: '3' }
        ]
      }
    ]
  },
  {
    title: '4. Riwayat dan Pengalaman Kerja',
    fields: [
      { name: 'TotalWorkingYears', label: 'Total Pengalaman Kerja (Tahun)', min: 0, max: 40 },
      { name: 'YearsAtCompany', label: 'Lama Bekerja di Perusahaan (Tahun)', min: 0, max: 40 },
      { name: 'YearsInCurrentRole', label: 'Lama di Jabatan Saat Ini (Tahun)', min: 0, max: 18 },
      { name: 'YearsSinceLastPromotion', label: 'Tahun Sejak Promosi Terakhir', min: 0, max: 15 },
      { name: 'YearsWithCurrManager', label: 'Lama Bekerja dengan Manajer Saat Ini (Tahun)', min: 0, max: 17 },
      { name: 'TrainingTimesLastYear', label: 'Jumlah Pelatihan Tahun Lalu', min: 0, max: 6 }
    ]
  }
]

const result = ref('')
const loading = ref(false)

async function predict() {
  result.value = ''
  loading.value = true

  try {
    const response = await fetch('http://127.0.0.1:5000/api/predict', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(form)
    })

    const data = await response.json()

    if (!response.ok) {
      throw new Error(data.message || 'Prediksi gagal dilakukan.')
    }

    result.value =
      `${data.message}. Tingkat risiko: ${data.risk_percentage}%.`
  } catch (error) {
    result.value = `Terjadi kesalahan: ${error.message}`
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.prediction-page {
  padding: 40px;
}

.page-heading h1 {
  font-size: 26px;
  margin-bottom: 10px;
}

.page-heading p,
.description {
  color: #858A86;
  font-size: 14px;
  line-height: 1.6;
}

.form-card {
  background: #FFFFFF;
  border: 1px solid #E1E7E3;
  border-radius: 12px;
  padding: 30px;
  margin-top: 30px;
  max-width: 1000px;
}

.form-card h2 {
  font-size: 19px;
  margin-bottom: 8px;
}

.form-section {
  margin-top: 32px;
}

.form-section h3 {
  font-size: 16px;
  color: #24594C;
  padding-bottom: 12px;
  border-bottom: 1px solid #E1E7E3;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 22px;
  margin-top: 22px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 9px;
  min-width: 0;
}

.field label {
  font-size: 13px;
  font-weight: 600;
}

.dataset-label {
  color: #858A86;
  font-size: 11px;
  margin-top: -5px;
}

.field input,
.field select {
  width: 100%;
  height: 44px;
  border: 1px solid #E1E7E3;
  border-radius: 7px;
  padding: 0 12px;
  background: #FFFFFF;
  color: #26352F;
  outline: none;
  box-sizing: border-box;
}

.field input:focus,
.field select:focus {
  border-color: #24594C;
}

.field-hint {
  color: #858A86;
  font-size: 11px;
}

form button {
  margin-top: 32px;
  padding: 13px 22px;
  border: none;
  border-radius: 7px;
  background: #24594C;
  color: white;
  font-weight: 600;
  cursor: pointer;
}

form button:disabled {
  opacity: 0.6;
  cursor: wait;
}

.result {
  margin-top: 25px;
  padding: 18px;
  background: #EAF1ED;
  border-radius: 8px;
  color: #24594C;
}

.result h3 {
  margin-bottom: 8px;
}

@media (max-width: 650px) {
  .prediction-page {
    padding: 22px;
  }

  .form-card {
    padding: 20px;
  }

  .form-grid {
    grid-template-columns: 1fr;
  }
}
</style>
