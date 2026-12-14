import streamlit as st
import random

st.set_page_config(
    page_title="Untuk Kesayanganku ❤️",
    page_icon="💗",
    layout="centered"
)

# DESAIN WEBSITE
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffe0ec, #fff0f5, #ffd6e7);
}
h1, h2, h3, p, label {
    color: #a83262;
}
.kartu {
    background-color: #ffffff;
    padding: 22px;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0 4px 15px #e8a6bf;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

# JUDUL
st.markdown("<h1 style='text-align:center;'>💗 Untuk Kesayanganku 💗</h1>",
            unsafe_allow_html=True)

st.markdown(
    "<p style='text-align:center;'>Walaupun jarak memisahkan, kamu tetap menjadi seseorang yang istimewa.</p>",
    unsafe_allow_html=True
)

st.write("---")

# PEMBUKA
st.markdown("## Hai, Sayangku! 🥰")

st.write("""
Aku membuat halaman kecil ini khusus untuk kamu.
Mungkin sederhana, tetapi ada banyak perasaan dan ucapan
yang ingin aku sampaikan di dalamnya.

Terima kasih sudah hadir dalam hidupku.
Terima kasih atas perhatian, kesabaran, waktu,
dan semua perlakuan baik yang selama ini kamu berikan.
""")

# SURAT TERIMA KASIH
st.write("---")
st.markdown("## 💌 Surat Kecil Untukmu")

if st.button("Buka Surat Rahasia 💌", use_container_width=True):
    st.balloons()
    st.success("Surat khusus untuk seseorang yang istimewa ❤️")

    st.write("""
    Sayang,

    Terima kasih sudah menjadi bagian dari hari-hariku.
    Terima kasih karena selalu berusaha memahami aku,
    menerima kekuranganku, dan memberikan perhatian
    dengan caramu sendiri.

    Aku tahu hubungan jarak jauh bukan hal yang selalu mudah.
    Ada waktu ketika kita hanya bisa saling menyapa lewat layar,
    ada rindu yang harus ditahan, dan ada banyak cerita
    yang belum bisa kita lakukan bersama.

    Tetapi aku bersyukur karena sampai sekarang kita masih
    bisa saling berbagi cerita, tertawa, dan memberikan
    semangat satu sama lain.

    Aku tidak bisa menjanjikan semuanya akan selalu sempurna.
    Namun, aku ingin terus belajar menjadi seseorang
    yang lebih baik dalam hubungan ini.

    Terima kasih untuk semua hal kecil yang mungkin
    tidak pernah kamu sadari betapa berharganya bagiku.

    Aku menghargai setiap waktu yang kita punya.
    Semoga suatu hari nanti kita bisa bertemu,
    tertawa bersama, dan membuat kenangan indah
    tanpa harus terhalang jarak.

    Jangan lupa bahagia, ya. Kamu berharga! ❤️
    """)

# KEJUTAN 1
st.write("---")
st.markdown("## 🎁 Kejutan Pertama")

if st.button("Klik untuk membuka hadiah 🎀", use_container_width=True):
    st.snow()
    st.markdown("""
    <div class="kartu">
    <h2>🎀 HADIAH SPESIAL 🎀</h2>
    <h3>Hadiahku adalah ucapan terima kasih!</h3>
    <p>Terima kasih sudah menjadi bagian dari cerita hidupku.</p>
    <h1>❤️</h1>
    </div>
    """, unsafe_allow_html=True)

# KEJUTAN 2
st.write("---")
st.markdown("## 💬 Pesan Acak Untukmu")

pesan = [
    "Jangan lupa makan dan istirahat, ya! ❤️",
    "Semangat menjalani hari ini. Kamu pasti bisa!",
    "Jarak kita jauh, tetapi perhatian tidak harus jauh.",
    "Kalau hari ini melelahkan, semoga besok lebih menyenangkan.",
    "Terima kasih sudah bertahan dan terus berusaha.",
    "Kamu itu spesial, jangan pernah meragukan dirimu sendiri.",
    "Jangan terlalu sering cemberut, nanti dikira lagi loading 😂",
    "Kalau rindu bisa dikirim lewat paket, mungkin sudah satu truk."
]

if st.button("Kasih aku pesan ❤️", use_container_width=True):
    st.info(random.choice(pesan))

# KEJUTAN 3
st.write("---")
st.markdown("## 😂 Bagian Lucu")

candaan = [
    "Kamu tahu nggak kenapa WiFi kalah sama kamu? Karena WiFi cuma menghubungkan internet, kalau kamu menghubungkan hati. 😂",
    "Aku mau komplain nih, kenapa kamu bisa muncul terus di pikiranku? 😂",
    "Kalau rindu bisa jadi saldo, mungkin aku sudah jadi sultan.",
    "Jarak boleh jauh, tetapi kalau disuruh kirim foto lucu, jangan lama-lama ya! 🤣"
]

if st.button("Buat aku ketawa 🤣", use_container_width=True):
    st.warning(random.choice(candaan))

# KEJUTAN 4
st.write("---")
st.markdown("## 🧸 Kotak Rahasia")

with st.expander("Buka kotak rahasia ini"):
    st.write("""
    🧸 Satu boneka virtual untukmu.

    🌷 Satu bunga virtual untukmu.

    🍫 Satu cokelat virtual untukmu.

    ❤️ Dan satu ucapan terima kasih yang tidak pernah habis.
    """)

# KEJUTAN 5
st.write("---")
st.markdown("## 🥺 Kalau Kamu Sedang Sedih")

if st.button("Buka pesan penyemangat", use_container_width=True):
    st.info("""
    Tidak apa-apa kalau hari ini terasa berat.
    Kamu tidak harus selalu terlihat kuat.
    Istirahatlah sebentar, tarik napas, dan beri dirimu waktu.
    Semoga besok ada lebih banyak hal baik yang datang.
    ❤️
    """)

# KEJUTAN 6
st.write("---")
st.markdown("## 💗 Seberapa Besar Rindumu?")

pilihan = st.radio(
    "Pilih jawaban yang paling cocok:",
    [
        "Sedikit saja 🤏",
        "Lumayan banyak 🥺",
        "Banyak banget ❤️",
        "Tidak bisa dihitung 😂"
    ],
    key="pilihan_rindu"
)

if st.button("Kirim jawaban"):
    st.success("Jawaban diterima! Sekarang gantian aku yang kirim rindu. ❤️")

# KEJUTAN 7
st.write("---")
st.markdown("## 🌹 Tiga Hal Kecil Untukmu")

with st.expander("Alasan kamu istimewa"):
    st.write("""
    1. Kamu punya cara sendiri untuk membuat hari terasa menyenangkan.
    2. Kamu sudah memberikan banyak cerita dan kenangan.
    3. Kehadiranmu adalah sesuatu yang aku syukuri.
    """)

# KEJUTAN TERAKHIR
st.write("---")
st.markdown("## 🎉 Kejutan Terakhir")

if st.button("Jangan dibuka kalau belum siap 😆", use_container_width=True):
    st.balloons()
    st.snow()
    st.markdown("""
    <div class="kartu">
    <h1>❤️ TERIMA KASIH ❤️</h1>
    <h2>Kamu adalah bagian istimewa dari ceritaku.</h2>
    <p>Semoga hubungan kita selalu dipenuhi kebahagiaan,
    pengertian, dan hal-hal baik.</p>
    <h1>💗🌷🧸</h1>
    </div>
    """, unsafe_allow_html=True)

# PENUTUP
st.write("---")
st.markdown("""
<div class="kartu">
<h2>Made with ❤️</h2>
<p>Dibuat khusus untuk seseorang yang istimewa.</p>
<p>Jangan lupa tersenyum hari ini! 😊</p>
</div>
""", unsafe_allow_html=True)

st.caption("Website kecil dengan banyak rasa sayang ❤️")
