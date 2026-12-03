import streamlit as st

st.set_page_config(page_title="Kalkulator Perbandingan Harga", page_icon="🛒")

st.title("🛒 Kalkulator Perbandingan Harga Barang")
st.write("Bandingkan dua produk untuk mengetahui mana yang paling hemat per satuan berat atau volume.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Produk A")
    nama_a = st.text_input("Nama Produk A", value="Produk A")
    harga_a = st.number_input("Harga Produk A (Rp)", min_value=0.0, value=10000.0, step=500.0)
    jumlah_a = st.number_input("Berat / Volume A (gram atau ml)", min_value=0.1, value=250.0, step=10.0)

with col2:
    st.subheader("Produk B")
    nama_b = st.text_input("Nama Produk B", value="Produk B")
    harga_b = st.number_input("Harga Produk B (Rp)", min_value=0.0, value=18000.0, step=500.0)
    jumlah_b = st.number_input("Berat / Volume B (gram atau ml)", min_value=0.1, value=500.0, step=10.0)

if st.button("Hitung & Bandingkan", type="primary"):
    satuan_a = harga_a / jumlah_a
    satuan_b = harga_b / jumlah_b

    st.divider()
    st.subheader("Hasil Perbandingan:")
    st.write(f"**{nama_a}**: Rp {satuan_a:,.2f} per gram/ml")
    st.write(f"**{nama_b}**: Rp {satuan_b:,.2f} per gram/ml")

    if satuan_a < satuan_b:
        selisih = satuan_b - satuan_a
        st.success(f"✅ **{nama_a}** lebih hemat Rp {selisih:,.2f} per satuan!")
    elif satuan_b < satuan_a:
        selisih = satuan_a - satuan_b
        st.success(f"✅ **{nama_b}** lebih hemat Rp {selisih:,.2f} per satuan!")
    else:
        st.info("⚖️ Kedua produk memiliki harga per satuan yang sama.")
