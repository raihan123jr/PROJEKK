import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# =========================================
# 1. KONFIGURASI HALAMAN & CSS KUSTOM
# =========================================
st.set_page_config(page_title="HR ANALYSIS MANAGEMENT", layout="wide", page_icon="🏢")

st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF; }
    
    /* Header Styling */
    .main-title {
        color: #002147;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        font-size: 38px;
        font-weight: bold;
        margin: 0;
        padding-left: 10px;
    }

    /* Tab Navigasi Tengah Atas - Direvisi Lebih Longgar */
    .stTabs [data-baseweb="tab-list"] {
        display: flex; 
        justify-content: center;
        background-color: #007BFF; 
        padding: 12px; 
        border-radius: 10px;
        gap: 20px; /* Melonggarkan jarak antar tab */
    }
    .stTabs [data-baseweb="tab"] { 
        color: #FFFFFF !important; 
        font-size: 16px; 
        padding: 10px 25px !important; /* Melonggarkan ruang klik di dalam tab */
        margin: 0 5px !important;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] { 
        background-color: #0056b3 !important; 
        border-radius: 5px; 
    }

    /* Form & Text Styling */
    label p { color: #1A1A1A !important; font-weight: 800 !important; font-size: 16px !important; }
    
    /* Kartu Penjelasan */
    .card { 
        background-color: #F8F9FA; 
        padding: 25px; 
        border-radius: 12px; 
        border: 1px solid #E5E7EB; 
        margin-bottom: 15px; 
    }
    
    /* FOTO DEVELOPER DENGAN BORDER BIRU TEBAL */
    .dev-photo {
        border: 5px solid #007BFF;
        border-radius: 15px;
        box-shadow: 0px 4px 15px rgba(0, 123, 255, 0.3);
        overflow: hidden;
        display: inline-block;
    }

    /* Footer */
    .footer { 
        position: relative; 
        width: 100%; 
        background-color: #F8F9FA; 
        color: #6B7280; 
        text-align: center; 
        padding: 20px; 
        border-top: 1px solid #E5E7EB; 
        font-size: 14px; 
        margin-top: 50px; 
    }
    
    /* Tombol Prediksi */
    .stButton>button { 
        background-color: #007BFF !important; 
        color: white !important; 
        border-radius: 10px !important; 
        font-weight: bold !important; 
        height: 3.5em !important; 
        width: 100%; 
        border: none !important; 
    }
    </style>
    """, unsafe_allow_html=True)

# =========================================
# 2. HEADER: LOGO SEKOLAH (KIRI ATAS) & JUDUL
# =========================================
h_col1, h_col2 = st.columns([1, 7])
with h_col1:
    try:
        st.image("logosmk.png", width=110)
    except:
        st.write("📂 `[logo_sekolah.png]`")

with h_col2:
    st.markdown("<h1 class='main-title'>HR ANALYSIS MANAGEMENT</h1>", unsafe_allow_html=True)

st.markdown("<hr style='border: 1.5px solid #007BFF; margin-top: 5px; margin-bottom: 25px;'>", unsafe_allow_html=True)

# =========================================
# 3. LOAD ASSETS (MODEL & ENCODER)
# =========================================
@st.cache_resource
def load_assets():
    model = joblib.load('model_karyawan_terbaik.joblib')
    features = joblib.load('features_list.pkl')
    encoders = joblib.load('encoders_hr.pkl')
    return model, features, encoders

model, features, encoders = load_assets()

# =========================================
# 4. SIDEBAR
# =========================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/912/912318.png", width=100)
    st.title("HR Dashboard")
    st.markdown("---")
    st.write("**Pengembang:**")
    st.write("Raihan Luthfi Yanuar")
    st.write("**Program Keahlian:**")
    st.write("Rekayasa Perangkat Lunak")
    st.markdown("---")
    st.info("Sistem berbasis Artificial Intelligence untuk mendeteksi risiko retensi karyawan secara presisi.")

# =========================================
# 5. NAVIGASI TAB UTAMA
# =========================================
tab_predict, tab_info, tab_notebook, tab_about = st.tabs([
    "🔮 PREDIKSI RISIKO", 
    "📖 PENJELASAN SISTEM", 
    "🖥️ PROSES TEKNIS & KODE", 
    "👨‍💻 TENTANG DEVELOPER"
])

# -----------------------------------------
# TAB 1: FORM PREDIKSI (2 KOLOM)
# -----------------------------------------
with tab_predict:
    st.title("🔮 Analisis Prediksi Attrition")
    st.write("Masukkan data atribut karyawan di bawah ini untuk memulai pemrosesan klasifikasi.")
    
    with st.form("main_form"):
        p_col1, p_col2 = st.columns(2)
        user_input = {}
        
        with p_col1:
            st.markdown("#### 👤 Atribut Personal")
            user_input['Age'] = st.number_input("Usia (Tahun)", 18, 60, 30)
            user_input['Gender'] = st.selectbox("Jenis Kelamin", encoders['Gender'].classes_)
            user_input['MaritalStatus'] = st.selectbox("Status Pernikahan", encoders['MaritalStatus'].classes_)
            user_input['EducationField'] = st.selectbox("Bidang Pendidikan", encoders['EducationField'].classes_)
            user_input['DistanceFromHome'] = st.slider("Jarak Rumah ke Kantor (km)", 1, 50, 10)
            user_input['MonthlyIncome'] = st.number_input("Gaji Bulanan ($)", 1000, 20000, 5000)
            user_input['YearsAtCompany'] = st.number_input("Total Masa Kerja di Perusahaan (Tahun)", 0, 40, 5)
            
        with p_col2:
            st.markdown("#### 💼 Atribut Pekerjaan & Sentimen")
            user_input['Department'] = st.selectbox("Departemen", encoders['Department'].classes_)
            user_input['JobRole'] = st.selectbox("Posisi Jabatan", encoders['JobRole'].classes_)
            user_input['JobLevel'] = st.selectbox("Level Jabatan", [1, 2, 3, 4, 5])
            user_input['BusinessTravel'] = st.selectbox("Frekuensi Dinas", encoders['BusinessTravel'].classes_)
            user_input['OverTime'] = st.selectbox("Sering Lembur?", encoders['OverTime'].classes_)
            user_input['JobSatisfaction'] = st.select_slider("Tingkat Kepuasan Kerja", [1, 2, 3, 4], value=3)
            user_input['EnvironmentSatisfaction'] = st.select_slider("Kepuasan Lingkungan Kerja", [1, 2, 3, 4], value=3)
            user_input['WorkLifeBalance'] = st.select_slider("Keseimbangan Hidup (WLB)", [1, 2, 3, 4], value=3)
            
        predict_btn = st.form_submit_button("🚀 JALANKAN PROSES PREDIKSI")

    if predict_btn:
        input_df = pd.DataFrame([user_input])[features]
        res = model.predict(input_df)[0]
        prob = model.predict_proba(input_df)[0]
        
        st.markdown("---")
        res_col1, res_col2 = st.columns(2)
        
        with res_col1:
            if res == 1 or res == 'Yes':
                st.error("### HASIL: KARYAWAN BERPOTENSI KELUAR (RESIGN)")
                st.metric("Skor Risiko Attrition", f"{prob[1]*100:.1f}%")
            else:
                st.success("### HASIL: KARYAWAN BERPOTENSI BERTAHAN (LOYAL)")
                st.metric("Skor Loyalitas", f"{prob[0]*100:.1f}%")
                
        with res_col2:
            st.write("#### 📝 Rekomendasi Tindakan Manajerial:")
            if user_input['OverTime'] == 'Yes':
                st.warning("⚠️ Karyawan memiliki jam lembur ekstra. Perlu restrukturisasi pembagian tugas demi mencegah burnout.")
            if user_input['JobSatisfaction'] < 3:
                st.warning("⚠️ Skor kepuasan kerja berada di bawah ambang batas standar. Diperlukan mediasi pribadi.")
            st.info("Saran Umum: Evaluasi berkala kecocokan jenjang karir dan penyesuaian kompensasi pasar.")
        
        st.write("### 📊 Perbandingan Probabilitas Klasifikasi")
        chart_df = pd.DataFrame({
            'Kategori': ['Bertahan', 'Keluar'],
            'Persentase (%)': [prob[0]*100, prob[1]*100]
        })
        fig = px.bar(chart_df, x='Kategori', y='Persentase (%)', color='Kategori', 
                     text_auto='.1f', color_discrete_map={'Bertahan': '#28A745', 'Keluar': '#DC3545'})
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

# -----------------------------------------
# TAB 2: PENJELASAN SISTEM & INDIKATOR
# -----------------------------------------
with tab_info:
    st.title("📖 Dokumentasi & Logika Parameter")
    st.write("Berikut adalah penjelasan mengapa parameter-parameter ini digunakan untuk memprediksi risiko resign (attrition).")

    st.markdown("### 👤 Kategori 1: Profil & Stabilitas Personal")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("""
        <div class="card">
            <p><b>• Usia (Age):</b> Karyawan muda cenderung memiliki mobilitas tinggi untuk mencoba peluang baru, sedangkan karyawan senior biasanya lebih mencari stabilitas kerja jangka panjang.</p>
            <p><b>• Jarak Rumah (Distance From Home):</b> Jarak tempuh harian yang ekstrem meningkatkan kelelahan fisik, biaya transportasi, dan stres harian, yang sering menjadi alasan utama pengunduran diri.</p>
        </div>
        """, unsafe_allow_html=True)
    with col_b:
        st.markdown("""
        <div class="card">
            <p><b>• Status Pernikahan:</b> Memiliki korelasi dengan tingkat stabilitas ekonomi, prioritas hidup, serta kebutuhan akan benefit jaminan kesehatan keluarga.</p>
            <p><b>• Bidang Pendidikan:</b> Menandakan keselarasan antara kompetensi akademis dengan porsi pekerjaan praktis yang sedang ditangani saat ini.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 💼 Kategori 2: Karir & Beban Kerja")
    col_c, col_d = st.columns(2)
    with col_c:
        st.markdown("""
        <div class="card">
            <p><b>• Overtime (Lembur):</b> Indikator paling krusial. Jam kerja lembur yang tidak terkendali memicu kejenuhan fisik (burnout) yang meningkatkan peluang pengunduran diri secara drastis.</p>
            <p><b>• Level Jabatan (Job Level):</b> Menentukan tanggung jawab struktural. Tingkatan level yang rendah seringkali sensitif terhadap jenjang karir yang stagnan.</p>
        </div>
        """, unsafe_allow_html=True)
    with col_d:
        st.markdown("""
        <div class="card">
            <p><b>• Perjalanan Dinas (Business Travel):</b> Intensitas dinas luar kota yang terlalu sering berpotensi mengganggu stabilitas pembagian waktu personal karyawan.</p>
            <p><b>• Masa Kerja (Years At Company):</b> Menunjukkan tahapan adaptasi. Tahun pertama dan kedua merupakan fase krusial bertahannya seorang karyawan baru.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 📈 Kategori 3: Kesejahteraan & Kepuasan")
    st.markdown("""
    <div class="card">
        <p><b>• Gaji Bulanan (Monthly Income):</b> Faktor finansial primer. Gaji yang berada di bawah standar pasaran posisi sejenis berpeluang mengaktifkan retensi negatif.</p>
        <p><b>• Kepuasan Kerja (Job Satisfaction):</b> Penilaian subjektif dari skala 1-4 terhadap kebahagiaan melakukan tanggung jawab harian.</p>
        <p><b>• Kepuasan Lingkungan (Environment Satisfaction):</b> Kondisi hubungan timbal balik sosial antar rekan kerja, budaya divisi, serta sarana fasilitas ruang kerja.</p>
        <p><b>• Work-Life Balance:</b> Keseimbangan dinamis waktu personal dan profesional. Faktor penunjang utama produktivitas jangka panjang.</p>
    </div>
    """, unsafe_allow_html=True)

    st.info("""
    💡 **Keterangan Matriks Penilaian Sentimen (Skala 1-4):**
    - **1 (Low):** Sangat Buruk / Tidak Nyaman
    - **2 (Medium):** Kurang Baik / Kurang Nyaman
    - **3 (High):** Baik / Nyaman
    - **4 (Very High):** Sangat Baik / Sangat Nyaman
    """)

# -----------------------------------------
# TAB 3: PROSES TEKNIS & KODE JUPYTER
# -----------------------------------------
with tab_notebook:
    st.title("🖥️ Dokumentasi Kode Jupyter Notebook")
    st.write("Potongan kode utama yang digunakan selama fase eksplorasi data, rekayasa fitur, hingga pengemasan model.")
    
    with st.expander("1. Tahap Data Preparation & Cleaning"):
        st.code("""
# Memasukkan library utama
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv('dataset_karyawan.csv')

# Menentukan Fitur yang digunakan
features = ['Age', 'BusinessTravel', 'Department', 'DistanceFromHome', 'EducationField', 
            'EnvironmentSatisfaction', 'Gender', 'JobLevel', 'JobRole', 'JobSatisfaction', 
            'MaritalStatus', 'MonthlyIncome', 'OverTime', 'WorkLifeBalance', 'YearsAtCompany']
        """, language='python')

    with st.expander("2. Tahap Label Encoding (Translasi Teks ke Angka)"):
        st.code("""
from sklearn.preprocessing import LabelEncoder

encoders = {}
categorical_cols = ['BusinessTravel', 'Department', 'EducationField', 'Gender', 'JobRole', 'MaritalStatus', 'OverTime']

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le
        """, language='python')

    with st.expander("3. Tahap Pemodelan (Logistic Regression)"):
        st.code("""
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Memisahkan Fitur dan Target
X = df[features]
y = df['Attrition']

# Split data (80% Training, 20% Testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Inisialisasi Model & Fitting
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

print(f"Akurasi Model: {model.score(X_test, y_test)}")
        """, language='python')

    with st.expander("4. Tahap Menyimpan Model (Export)"):
        st.code("""
import joblib

# Menyimpan model dan kelengkapannya untuk Streamlit
joblib.dump(model, 'model_karyawan_terbaik.joblib')
joblib.dump(encoders, 'encoders_hr.pkl')
joblib.dump(features, 'features_list.pkl')
        """, language='python')

# -----------------------------------------
# TAB 4: TENTANG DEVELOPER (UPDATE CARD KONTAK AKTIF)
# -----------------------------------------
with tab_about:
    st.title("👨‍💻 Profil Pengembang")
    col_d1, col_d2, col_d3 = st.columns([1, 2, 2])
    
    with col_d1:
        st.markdown('<div class="dev-photo">', unsafe_allow_html=True)
        try:
            st.image("foto_profil.jpeg", use_container_width=True)
        except:
            st.image("https://cdn-icons-png.flaticon.com/512/6840/6840478.png", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_d2:
        st.markdown("""
        <div class="card" style="height: 100%;">
            <h4>Raihan Luthfi Yanuar</h4>
            <p><b>Program Keahlian:</b><br>Rekayasa Perangkat Lunak</p>
            <hr style="border: 0.5px solid #E5E7EB;">
            <h5>Latar Belakang Proyek:</h5>
            <p>Sistem ini dirancang untuk mengintegrasikan analisis prediktif berbasis machine learning ke dalam manajemen operasional HR secara praktis dan intuitif.</p>
        </div>
        """, unsafe_allow_html=True)

    with col_d3:
        # Silakan ganti bagian '#' dengan username atau nomor kontak asli milik Anda
        st.markdown("""
        <div class="card" style="height: 100%;">
            <h4>📇 Informasi Kontak</h4>
            <hr style="border: 0.5px solid #E5E7EB;">
            <p>Silakan hubungi saya melalui platform di bawah ini jika memerlukan informasi lebih lanjut:</p>
            <p><b>💬 WhatsApp:</b><br><a href="https://wa.me/6285712432816" target="_blank" style="text-decoration: none; color: #25D366; font-weight: bold;">+62 857-1243-2816</a></p>
            <p><b>📸 Instagram:</b><br><a href="https://instagram.com/reeaaaaann" target="_blank" style="text-decoration: none; color: #E1306C; font-weight: bold;">@reeaaaann</a></p>
            <p><b>🐙 GitHub:</b><br><a href="https://github.com/raihan123jr" target="_blank" style="text-decoration: none; color: #007BFF; font-weight: bold;">github.com/raihan123jr ↗️</a></p>
        </div>
        """, unsafe_allow_html=True)

# =========================================
# 6. FOOTER HALAMAN
# =========================================
st.markdown("""
    <div class="footer">
        © 2024 HR ANALYSIS MANAGEMENT | Raihan Luthfi Yanuar | Rekayasa Perangkat Lunak
    </div>
    """, unsafe_allow_html=True)
