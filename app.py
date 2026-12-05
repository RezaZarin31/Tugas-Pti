from io import BytesIO
import qrcode
import streamlit as st

# Konfigurasi halaman
st.set_page_config(page_title="Generator Kode QR", page_icon="📱", layout="centered")

st.title("📱 Generator Kode QR")
st.write("Buat Kode QR instan dari teks atau tautan URL, lengkap dengan opsi kustomisasi.")

# Input teks atau URL
data_input = st.text_input(
    "Masukkan Teks atau Tautan URL:",
    placeholder="Contoh: https://google.com atau Halo Dunia!",
)

# Pengaturan tambahan di dalam expander agar tampilan tetap rapi
with st.expander("⚙️ Pengaturan Tampilan (Opsional)"):
    col1, col2 = st.columns(2)
    with col1:
        fill_color = st.color_picker("Warna Kode QR", "#000000")
        box_size = st.slider("Ukuran Kotak (Resolusi)", min_value=5, max_value=20, value=10)
    with col2:
        back_color = st.color_picker("Warna Latar Belakang", "#FFFFFF")
        border = st.slider("Ketebalan Garis Tepi (Border)", min_value=1, max_value=10, value=4)

# Tombol untuk memproses
if st.button("Buat Kode QR", type="primary"):
    if data_input.strip() == "":
        st.warning("⚠️ Silakan masukkan teks atau tautan URL terlebih dahulu.")
    else:
        # Konfigurasi objek QRCode
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=box_size,
            border=border,
        )
        qr.add_data(data_input)
        qr.make(fit=True)

        # Membuat gambar QR dengan warna pilihan
        img = qr.make_image(fill_color=fill_color, back_color=back_color)

        # Menyimpan gambar ke dalam memori (buffer) agar bisa ditampilkan dan diunduh
        buf = BytesIO()
        img.save(buf, format="PNG")
        byte_im = buf.getvalue()

        # Menampilkan hasil
        st.success("✅ Kode QR berhasil dibuat!")
        st.image(byte_im, caption="Hasil Kode QR Anda", use_container_width=False)

        # Tombol download
        st.download_button(
            label="📥 Unduh Kode QR (PNG)",
            data=byte_im,
            file_name="kode_qr.png",
            mime="image/png",
        )
