import os
import streamlit as st
import numpy as np
import pickle

page_bg_img = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://w0.peakpx.com/wallpaper/509/267/HD-wallpaper-calming-quotes-to-relieve-stress-and-anxiety-thumbnail.jpg");
    background-size: cover;
    background-position: center center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}

[data-testid="stHeader"] {
    background-color: rgba(0,0,0,0);
}

[data-testid="stToolbar"] {
    right: 2rem;
}

[data-testid="stSidebar"] {
    background-color: rgba(255,255,255,0.1);
}
</style>
"""

st.markdown(page_bg_img, unsafe_allow_html=True)

# Buat layout menggunakan columns
col1, col2 = st.columns([1, 5])  # Kolom pertama untuk gambar, kedua untuk judul

with col1:
    st.markdown(
        """
        <style>
        img {
            padding-top: 5px;  /* Atur padding agar gambar lebih sejajar */
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.image("logo_vibeguard.png", width=100)  # Tambahkan logo di kolom kiri

with col2:
    st.title("Vibeguard - Stress Level Prediction")  # Judul

# Fungsi Prediksi
def stresslevel_prediction(input_data, model, scaler):

    # Mengubah input menjadi numpy array
    id_np_array = np.asarray(input_data, dtype=float)
    id_reshaped = id_np_array.reshape(1, -1)
    
    # Melakukan standardisasi data menggunakan scaler
    id_scaled = scaler.transform(id_reshaped)

    # Prediksi menggunakan model
    prediction = model.predict(id_scaled)
    
    if prediction[0] == 0:
        return "Stress Level: LOW"
    elif prediction[0] == 1:
        return "Stress Level: MEDIUM"
    else:
        return "Stress Level: HIGH"

# Load model dan scaler
try:
    # Memuat model dan scaler dari file
    loaded_model = pickle.load(open('stress_trained.sav', 'rb'))
    scaler = pickle.load(open('scaler.sav', 'rb'))
except FileNotFoundError as e:
    st.error(f"File tidak ditemukan: {e}")
    loaded_model = None
    scaler = None

# Input dari pengguna
st.header('Masukkan Data untuk Prediksi')
Humidity = st.number_input('Humidity Value', step=0.1, format="%.2f")
Temperature = st.number_input('Body Temperature (In Fahrenheit)', step=0.1, format="%.2f")
Step_count = st.number_input('Step Count', step=1.0, format="%.0f")

# Tombol prediksi
if st.button('PREDICT'):
    if loaded_model and scaler:
        # Melakukan prediksi
        diagnosis = stresslevel_prediction([Temperature, Humidity, Step_count], loaded_model, scaler)
        # st.success(f"{diagnosis}")
        if diagnosis == "Stress Level: LOW":
            colored_container = """
            <div style="background-color: rgb(183, 217, 177); color: green; padding: 20px; border-radius: 10px; margin: 10px 0; opacity: 0.8;">
            {}
            </div>
            """
            st.markdown(colored_container.format("Stress Level: LOW"), unsafe_allow_html=True)
            col3, col4, col5 = st.columns([5, 5, 5])
            with col3:
                st.image("meditasi.jpg", width=250)
            
            with col4:
                st.image("trailing.jpg", width=250)
            
            with col5:
                st.image("writing.jpg", width=250)
            colored_container = """
            <div style="background-color: rgb(143, 178, 211); color:rgb(31, 41, 150); padding: 20px; border-radius: 10px; margin: 10px 0; opacity: 0.8;">
            {}
            </div>
            """
            st.markdown(colored_container.format("Kalau lagi nggak terlalu stres, coba deh buat diri kamu lebih rileks. Mungkin bisa coba meditasi atau latihan pernapasan sebentar. Kalau suka suasana alam, jalan-jalan santai di luar rumah bisa banget bikin pikiran lebih fresh. Dengerin musik kesukaanmu juga bisa jadi cara yang asyik untuk ngelepasin stress ringan. Atau, kalau kamu suka kegiatan kreatif, coba deh menggambar atau nulis sesuatu, siapa tahu bisa jadi momen me-time yang menyenangkan. Semangat terus yuk!"), unsafe_allow_html=True)
        elif diagnosis == "Stress Level: MEDIUM":
            colored_container = """
            <div style="background-color: rgb(217, 210, 177); color: rgb(162, 172, 21); padding: 20px; border-radius: 10px; margin: 10px 0; opacity: 0.8;">
            {}
            </div>
            """
            st.markdown(colored_container.format("Stress Level: MEDIUM"), unsafe_allow_html=True)
            col3, col4, col5 = st.columns([5, 5, 5])
            with col3:
                st.image("baking.jpg", width=250)
            
            with col4:
                st.image("guitaring.jpg", width=250)
            
            with col5:
                st.image("bath.jpg", width=250)
            colored_container = """
            <div style="background-color: rgb(143, 178, 211); color: rgb(31, 41, 150); padding: 20px; border-radius: 10px; margin: 10px 0; opacity: 0.8;">
            {}
            </div>
            """
            st.markdown(colored_container.format("Kalau lagi merasa agak stres, coba deh olahraga ringan. Lari kecil atau bersepeda bisa bantu melepaskan ketegangan tubuh dan bikin mood jadi lebih baik. Kadang, cuma baca buku atau ngobrol sama teman dekat juga bisa ngeredain stres. Kalau kamu lagi pengen coba hal baru, mungkin bisa eksplorasi hobi lain seperti masak, berkebun, atau mainin alat musik. Kalau memang butuh waktu untuk diri sendiri, mandilah air hangat, biarkan tubuh kamu rileks. Semangat ya!"), unsafe_allow_html=True)
        else:
            colored_container = """
            <div style="background-color: rgb(216, 138, 129); color: red; padding: 20px; border-radius: 10px; margin: 10px 0; opacity: 0.8;">
            {}
            </div>
            """
            st.markdown(colored_container.format("Stress Level: HIGH"), unsafe_allow_html=True)
            col3, col4, col5 = st.columns([5, 5, 5])
            with col3:
                st.image("watch.jpg", width=250)
            
            with col4:
                st.image("sleep.jpg", width=250)
            
            with col5:
                st.image("talk.jpg", width=250)
            colored_container = """
            <div style="background-color: rgb(143, 178, 211); color: rgb(31, 41, 150); padding: 20px; border-radius: 10px; margin: 10px 0; opacity: 0.8;">
            {}
            </div>
            """
            st.markdown(colored_container.format("Kalau stresnya udah tinggi banget, mungkin sekarang saatnya buat ngomong sama seseorang yang bisa bantu. Ngobrol sama terapis atau konselor bisa ngebantu banget buat ngeredain beban yang kamu rasakan. Coba juga latihan pernapasan atau mindfulness. Bener-bener fokus sama pernapasan bisa bantu banget buat menenangkan pikiran. Jangan lupa, tubuh juga perlu istirahat, jadi coba atur waktu buat ‘me-time’ kamu, nonton film atau tidur lebih banyak juga bisa bantu ngeredain stres. Kalau butuh lebih banyak energi, olahraga yang sedikit lebih intens seperti High-intensity interval training (HIIT) atau angkat beban bisa jadi pilihan untuk ngelepasin emosi dan stres. Oh, dan pijat atau akupunktur juga bisa membantu banget kalau tubuh kamu udah kaku. Semangat ya!"), unsafe_allow_html=True)
    else:
        st.error("Model atau scaler tidak tersedia. Pastikan file 'stress_trained.sav' dan 'scaler.sav' ada di direktori yang sama.")
