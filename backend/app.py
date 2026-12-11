
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import os

app = Flask(__name__)
CORS(app)

# Memuat model Machine Learning
model_path = os.path.join(
    os.path.dirname(__file__),
    'employee_attrition_model.pkl'
)

model = joblib.load(model_path)

# Daftar fitur yang digunakan model
fitur_model = [
    'Age', 'BusinessTravel', 'DailyRate', 'Department',
    'DistanceFromHome', 'Education', 'EducationField',
    'EnvironmentSatisfaction', 'Gender', 'HourlyRate',
    'JobInvolvement', 'JobLevel', 'JobRole', 'JobSatisfaction',
    'MaritalStatus', 'MonthlyIncome', 'MonthlyRate',
    'NumCompaniesWorked', 'OverTime', 'PercentSalaryHike',
    'PerformanceRating', 'RelationshipSatisfaction',
    'StockOptionLevel', 'TotalWorkingYears',
    'TrainingTimesLastYear', 'WorkLifeBalance',
    'YearsAtCompany', 'YearsInCurrentRole',
    'YearsSinceLastPromotion', 'YearsWithCurrManager'
]

# Validasi rentang angka
rentang_numerik = {
    'Age': (18, 60),
    'DailyRate': (102, 1499),
    'HourlyRate': (30, 100),
    'MonthlyIncome': (1009, 19999),
    'MonthlyRate': (2094, 26999),
    'DistanceFromHome': (1, 29),
    'JobLevel': (1, 5),
    'NumCompaniesWorked': (0, 9),
    'PercentSalaryHike': (11, 25),
    'TotalWorkingYears': (0, 40),
    'YearsAtCompany': (0, 40),
    'YearsInCurrentRole': (0, 18),
    'YearsSinceLastPromotion': (0, 15),
    'YearsWithCurrManager': (0, 17),
    'TrainingTimesLastYear': (0, 6),
    'Education': (1, 5),
    'EnvironmentSatisfaction': (1, 4),
    'JobInvolvement': (1, 4),
    'JobSatisfaction': (1, 4),
    'PerformanceRating': (3, 4),
    'RelationshipSatisfaction': (1, 4),
    'StockOptionLevel': (0, 3),
    'WorkLifeBalance': (1, 4)
}

# Validasi pilihan kategori
pilihan_kategori = {
    'BusinessTravel': [
        'Non-Travel', 'Travel_Rarely', 'Travel_Frequently'
    ],
    'Department': [
        'Sales', 'Research & Development', 'Human Resources'
    ],
    'EducationField': [
        'Life Sciences', 'Medical', 'Marketing',
        'Technical Degree', 'Other', 'Human Resources'
    ],
    'Gender': ['Male', 'Female'],
    'JobRole': [
        'Healthcare Representative', 'Human Resources',
        'Laboratory Technician', 'Manager',
        'Manufacturing Director', 'Research Director',
        'Research Scientist', 'Sales Executive',
        'Sales Representative'
    ],
    'MaritalStatus': ['Single', 'Married', 'Divorced'],
    'OverTime': ['Yes', 'No']
}


@app.route('/api/status', methods=['GET'])
def status():
    return jsonify({
        'status': 'success',
        'message': 'Backend AttritionPredict berhasil dijalankan!'
    })


@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        # Memastikan data berbentuk objek JSON
        if not isinstance(data, dict):
            return jsonify({
                'status': 'error',
                'message': 'Format data tidak valid.'
            }), 400

        # Memastikan seluruh fitur tersedia
        fitur_hilang = [
            fitur for fitur in fitur_model
            if fitur not in data
        ]

        if fitur_hilang:
            return jsonify({
                'status': 'error',
                'message': 'Data karyawan belum lengkap.'
            }), 400

        # Memvalidasi rentang dan tipe angka
        for fitur, (minimum, maksimum) in rentang_numerik.items():
            nilai = data[fitur]

            if isinstance(nilai, bool):
                return jsonify({
                    'status': 'error',
                    'message': f'{fitur} harus berupa angka.'
                }), 400

            try:
                angka = float(nilai)
            except (TypeError, ValueError):
                return jsonify({
                    'status': 'error',
                    'message': f'{fitur} harus berupa angka.'
                }), 400

            if not angka.is_integer():
                return jsonify({
                    'status': 'error',
                    'message': f'{fitur} harus berupa bilangan bulat.'
                }), 400

            if angka < minimum or angka > maksimum:
                return jsonify({
                    'status': 'error',
                    'message': (
                        f'{fitur} harus berada antara '
                        f'{minimum} dan {maksimum}.'
                    )
                }), 400

            data[fitur] = int(angka)

        # Memvalidasi pilihan kategori
        for fitur, pilihan in pilihan_kategori.items():
            if data[fitur] not in pilihan:
                return jsonify({
                    'status': 'error',
                    'message': f'Pilihan {fitur} tidak valid.'
                }), 400

        # Mengubah data menjadi DataFrame
        input_data = pd.DataFrame(
            [[data[fitur] for fitur in fitur_model]],
            columns=fitur_model
        )

        # Melakukan prediksi menggunakan model
        hasil = model.predict(input_data)[0]

        # Menghitung probabilitas kelas Yes
        probabilitas = model.predict_proba(input_data)[0]
        kelas_yes = list(model.classes_).index('Yes')
        risiko = probabilitas[kelas_yes]

        return jsonify({
            'status': 'success',
            'prediction': hasil,
            'risk_percentage': round(float(risiko) * 100, 2),
            'message': (
                'Berpotensi mengundurkan diri'
                if hasil == 'Yes'
                else 'Tidak terdeteksi berpotensi mengundurkan diri'
            )
        })

    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
