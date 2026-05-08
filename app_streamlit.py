import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# =========================================
# 1. KONFIGURASI HALAMAN
# =========================================
st.set_page_config(page_title="HR ANALYSIS MANAGEMENT", layout="wide", page_icon="🏢")

st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF; }
    
    /* Header Styling */
    .header-box {
        display: flex;
        align-items: center;
        padding: 10px;
        border-bottom: 3px solid #007BFF;
        margin-bottom: 30px;
    }
    .main-title {
        color: #002147;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        font-size: 36px;
        font-weight: bold;
        margin-left: 20px;
    }

    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        display: flex; justify-content: center;
        background-color: #007BFF; padding: 10px; border-radius: 10px;
    }
    .stTabs [data-baseweb="tab"] { color: #FFFFFF !important; font-size: 16px; }
    .stTabs [aria-selected="true"] { background-color: #0056b3 !important; border-radius: 5px; }

    /* Form & Text Styling */
    label p { color: #1A1A1A !important; font-weight: 800 !important; font-size: 16px !important; }
    .card { background-color: #F8F9FA; padding: 25px; border-radius: 12px; border: 1px solid #E5E7EB; margin-bottom: 15px; }
    
    /* FOTO DEVELOPER DENGAN BORDER */
    .dev-photo {
        border: 5px solid #007BFF;
        border-radius: 15px;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
    }

    /* Footer */
    .footer { position: relative; width: 100%; background-color: #F8F9FA; color: #6B7280; text-align: center; padding: 20px; border-top: 1px solid #E5E7EB; font-size: 14px; margin-top: 50px; }
    
    /* Button */
    .stButton>button { background-color: #007BFF !important; color: white !important; border-radius: 10px !important; font-weight: bold !important; height: 3.5em !important; width: 100%; border: none !important; }
    </style>
    """, unsafe_allow_html=True)

# =========================================
# 2. HEADER: LOGO SEKOLAH (KIRI) & JUDUL
# =========================================
h_col1, h_col2 = st.columns([1, 6])
with h_col1:
    # Ganti 'logo_sekolah.png' dengan file logo sekolahmu
    try:
        st.image("logosmk.png", width=120)
    except:
        st.write("📂 [Logo Sekolah]")

with h_col2:
    st.markdown("<h1 class='main-title'>HR ANALYSIS MANAGEMENT</h1>", unsafe_allow_html=True)

# =========================================
# 3. LOAD ASSETS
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
    st.image("https://cdn-icons-png.flaticon.com/512/912/912318.png", width=120)
    st.title("HR Dashboard")
    st.markdown("---")
    st.write("**User:** Raihan Luthfi Yanuar")
    st.write("**Role:** Developer")
    st.markdown("---")
    st.info("Sistem ini menggunakan kecerdasan buatan untuk membantu departemen SDM.")

# =========================================
# 5. NAVIGASI TAB
# =========================================
tab_predict, tab_info, tab_notebook, tab_about = st.tabs([
    "🔮 PREDIKSI RISIKO", 
    "📖 PENJELASAN SISTEM", 
    "🖥️ PROSES TEKNIS & KODE", 
    "👨‍💻 TENTANG DEVELOPER"
])

# --- TAB 1: PREDIKSI ---
with tab_predict:
    st.title("🔮 Form Analisis Attrition")
    with st.form("main_form"):
        p_col1, p_col2 = st.columns(2)
        user_input = {}
        with p_col1:
            st.markdown("#### 👤 Atribut Personal")
            user_input['Age'] = st.number_input("Usia (Tahun)", 18, 60, 30)
            user_input['Gender'] = st.selectbox("Jenis Kelamin", encoders['Gender'].classes_)
            user_input['MaritalStatus'] = st.selectbox("Status Pernikahan", encoders['MaritalStatus'].classes_)
            user_input['EducationField'] = st.selectbox("Bidang Pendidikan", encoders['EducationField'].classes_)
            user_input['DistanceFromHome'] = st.slider("Jarak Rumah (km)", 1, 50, 10)
            user_input['MonthlyIncome'] = st.number_input("Gaji Bulanan ($)", 1000, 20000, 5000)
            user_input['YearsAtCompany'] = st.number_input("Masa Kerja di Perusahaan", 0, 40, 5)
        with p_col2:
            st.markdown("#### 💼 Atribut Pekerjaan")
            user_input['Department'] = st.selectbox("Departemen", encoders['Department'].classes_)
            user_input['JobRole'] = st.selectbox("Posisi Jabatan", encoders['JobRole'].classes_)
            user_input['JobLevel'] = st.selectbox("Level Jabatan", [1,2,3,4,5])
            user_input['BusinessTravel'] = st.selectbox("Perjalanan Dinas", encoders['BusinessTravel'].classes_)
            user_input['OverTime'] = st.selectbox("Sering Lembur?", encoders['OverTime'].classes_)
            user_input['JobSatisfaction'] = st.select_slider("Kepuasan Kerja", [1,2,3,4], value=3)
            user_input['EnvironmentSatisfaction'] = st.select_slider("Kepuasan Lingkungan", [1,2,3,4], value=3)
            user_input['WorkLifeBalance'] = st.select_slider("Keseimbangan Hidup", [1,2,3,4], value=3)
        predict_btn = st.form_submit_button("🚀 MULAI ANALISIS DATA")

    if predict_btn:
        input_df = pd.DataFrame([user_input])[features]
        res = model.predict(input_df)[0]
        prob = model.predict_proba(input_df)[0]
        st.markdown("---")
        res_col1, res_col2 = st.columns(2)
        with res_col1:
            if res == 1 or res == 'Yes':
                st.error("### HASIL: BERPOTENSI RESIGN")
                st.metric("Skor Risiko", f"{prob[1]*100:.1f}%")
            else:
                st.success("### HASIL: BERPOTENSI TETAP")
                st.metric("Skor Loyalitas", f"{prob[0]*100:.1f}%")
        
        fig = px.bar(x=['Bertahan', 'Keluar'], y=[prob[0]*100, prob[1]*100], color=['Bertahan', 'Keluar'],
                     color_discrete_map={'Bertahan': '#28A745', 'Keluar': '#DC3545'}, title="Grafik Probabilitas")
        st.plotly_chart(fig, use_container_width=True)
# --- TAB 2: PENJELASAN (VERSI DETAIL PER INPUTAN) ---
with tab_info:
    st.title("📖 Dokumentasi & Logika Parameter")
    st.write("Berikut adalah penjelasan mendalam mengapa parameter-parameter ini digunakan untuk memprediksi risiko resign (attrition).")

    # Kategori 1: Faktor Demografi & Stabilitas
    with st.container():
        st.markdown("### 👤 Kategori 1: Profil & Stabilitas Personal")
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("""
            <div class="card">
                <p><b>• Usia (Age):</b> Karyawan muda cenderung memiliki mobilitas tinggi untuk mencoba peluang baru, sedangkan karyawan senior biasanya lebih mencari stabilitas.</p>
                <p><b>• Jarak Rumah (Distance From Home):</b> Jarak yang jauh meningkatkan stres fisik dan biaya transportasi, yang seringkali menjadi alasan utama pengunduran diri.</p>
            </div>
            """, unsafe_allow_html=True)
        with col_b:
            st.markdown("""
            <div class="card">
                <p><b>• Status Pernikahan:</b> Memengaruhi kebutuhan akan tunjangan keluarga dan kestabilan jam kerja.</p>
                <p><b>• Bidang Pendidikan:</b> Kecocokan antara latar belakang pendidikan dengan posisi saat ini memengaruhi rasa percaya diri dan loyalitas karyawan.</p>
            </div>
            """, unsafe_allow_html=True)

    # Kategori 2: Pekerjaan & Beban Kerja
    with st.container():
        st.markdown("### 💼 Kategori 2: Karir & Beban Kerja")
        col_c, col_d = st.columns(2)
        with col_c:
            st.markdown("""
            <div class="card">
                <p><b>• Overtime (Lembur):</b> Indikator terkuat. Lembur yang tidak terkendali menyebabkan burnout dan menurunkan Work-Life Balance secara drastis.</p>
                <p><b>• Level Jabatan (Job Level):</b> Menentukan tanggung jawab. Karyawan di level rendah seringkali lebih rentan resign jika tidak melihat jalur promosi yang jelas.</p>
            </div>
            """, unsafe_allow_html=True)
        with col_d:
            st.markdown("""
            <div class="card">
                <p><b>• Perjalanan Dinas (Business Travel):</b> Frekuensi perjalanan yang terlalu tinggi bisa mengganggu kehidupan pribadi dan memicu ketidakpuasan jangka panjang.</p>
                <p><b>• Masa Kerja (Years At Company):</b> Membantu model melihat fase loyalitas. Biasanya risiko resign tinggi ada pada tahun ke-1 atau ke-2 (fase adaptasi).</p>
            </div>
            """, unsafe_allow_html=True)

    # Kategori 3: Kepuasan & Finansial (Sentimen)
    with st.container():
        st.markdown("### 📈 Kategori 3: Kesejahteraan & Kepuasan")
        st.markdown("""
        <div class="card">
            <p><b>• Gaji Bulanan (Monthly Income):</b> Faktor ekonomi yang krusial. Jika gaji di bawah rata-rata industri untuk posisi yang sama, peluang resign meningkat.</p>
            <p><b>• Kepuasan Kerja (Job Satisfaction):</b> Mengukur kebahagiaan karyawan terhadap tugas harian yang mereka kerjakan.</p>
            <p><b>• Kepuasan Lingkungan (Environment Satisfaction):</b> Mengukur hubungan dengan rekan kerja, atasan, dan fasilitas fisik kantor.</p>
            <p><b>• Work-Life Balance:</b> Keseimbangan antara tuntutan profesional dan kehidupan personal. Nilai rendah di sini adalah alarm bahaya bagi HR.</p>
        </div>
        """, unsafe_allow_html=True)

    # Skala Penilaian Card
    st.info("""
    💡 **Catatan Skala (1-4):**
    - **1 (Low):** Sangat Buruk / Tidak Puas
    - **2 (Medium):** Kurang Puas
    - **3 (High):** Puas / Baik
    - **4 (Very High):** Sangat Puas / Sangat Baik
    """)
# --- TAB 3: PROSES TEKNIS (KODE) ---
with tab_notebook:
    st.title("🖥️ Alur Kerja Machine Learning")
    st.markdown("""
    Halaman ini menampilkan langkah-langkah teknis yang dilakukan di Jupyter Notebook, mulai dari pembersihan data hingga penyimpanan model.
    """)

    # --- Bagian 1: Data Loading & Exploration ---
    with st.expander("📊 1. Tahap Eksplorasi Data (EDA)", expanded=True):
        st.write("Membaca dataset dan melihat struktur data awal:")
        st.code("""
import pandas as pd

# Load dataset
df = pd.read_csv("dataset_karyawan.csv")

# Melihat 5 data teratas
print(df.head())

# Cek Missing Values
print(df.isna().sum())

# Cek Distribusi Target (Attrition)
print(df["Attrition"].value_counts())
        """, language='python')

    # --- Bagian 2: Preprocessing ---
    with st.expander("🛠️ 2. Preprocessing & Feature Engineering", expanded=False):
        st.write("Menyeleksi 15 fitur utama dan melakukan Encoding pada data kategori:")
        st.code("""
from sklearn.preprocessing import LabelEncoder
import joblib

# Fitur yang digunakan untuk prediksi
selected_features = [
    'Age', 'BusinessTravel', 'Department', 'DistanceFromHome', 
    'EducationField', 'EnvironmentSatisfaction', 'Gender', 'JobLevel', 
    'JobRole', 'JobSatisfaction', 'MaritalStatus', 'MonthlyIncome', 
    'OverTime', 'WorkLifeBalance', 'YearsAtCompany'
]

# Proses Encoding Teks ke Angka
encoders = {}
df_clean = df[selected_features + ['Attrition']].copy()

for col in df_clean.select_dtypes(include=['object']).columns:
    le = LabelEncoder()
    df_clean[col] = le.fit_transform(df_clean[col].astype(str))
    encoders[col] = le

# Simpan Encoders & List Fitur untuk Streamlit
joblib.dump(encoders, 'encoders_hr.pkl')
joblib.dump(selected_features, 'features_list.pkl')
        """, language='python')

    # --- Bagian 3: Modeling & Pipeline ---
    with st.expander("🤖 3. Pembangunan Pipeline & Pelatihan Model", expanded=False):
        st.write("Membangun Pipeline menggunakan ColumnTransformer dan Logistic Regression:")
        st.code("""
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer

# Splitting Data
X = df[selected_features]
y = df['Attrition']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Definisi Preprocessing Pipeline
numeric_cols = ['Age', 'DistanceFromHome', 'MonthlyIncome', 'YearsAtCompany', 'JobLevel', 
                'EnvironmentSatisfaction', 'JobSatisfaction', 'WorkLifeBalance']
categorical_cols = ['Department', 'EducationField', 'Gender', 'JobRole', 'MaritalStatus', 'OverTime']
ordinal_cols = ['BusinessTravel']

preprocessing = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_cols),
        ("ctg", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
        ("ord", OrdinalEncoder(), ordinal_cols)
    ]
)

# Training Model
model_log = Pipeline(steps=[
    ("preprocessing", preprocessing),
    ("model_log", LogisticRegression())
])

model_log.fit(X_train, y_train)
        """, language='python')

    # --- Bagian 4: Evaluation & Export ---
    with st.expander("💾 4. Evaluasi & Ekspor Model", expanded=False):
        st.write("Menampilkan hasil akurasi dan menyimpan model final:")
        st.code("""
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Prediksi Data Test
y_pred = model_log.predict(X_test)

print(f"Accuracy: {accuracy_score(y_test, y_pred)}")
print(classification_report(y_test, y_pred))

# Simpan Model Final
joblib.dump(model_log, 'model_karyawan_terbaik.joblib')
        """, language='python')

    st.success("✅ Seluruh proses di atas telah diintegrasikan ke dalam sistem prediksi ini.")
# --- TAB 4: DEVELOPER ---
with tab_about:
    st.title("👨‍💻 Tentang Pengembang")
    col_d1, col_d2 = st.columns([1, 2])
    with col_d1:
        # Menambahkan Border pada foto melalui HTML
        st.markdown('<div class="dev-photo">', unsafe_allow_html=True)
        try:
            st.image("foto_profil.jpeg", use_container_width=True)
        except:
            st.image("https://cdn-icons-png.flaticon.com/512/6840/6840478.png", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    with col_d2:
        st.markdown(f"""
        <div class="card">
            <h4>Raihan Luthfi Yanuar</h4>
            <p><b>Bidang Keahlian:</b> Rekayasa Perangkat Lunak</p>
            <hr>
            <p>Aplikasi <b>HR ANALYSIS MANAGEMENT</b> ini dikembangkan sebagai solusi cerdas berbasis data untuk membantu manajemen dalam pengambilan keputusan terkait sumber daya manusia.</p>
            <p>Fokus utama proyek ini adalah integritas data dan kemudahan penggunaan (User Experience) bagi admin HR.</p>
        </div>
        """, unsafe_allow_html=True)

# --- FOOTER ---
st.markdown('<div class="footer">© 2024 HR ANALYSIS MANAGEMENT | Raihan Luthfi Yanuar | Rekayasa Perangkat Lunak</div>', unsafe_allow_html=True)