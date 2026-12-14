import streamlit as st
import pandas as pd
from io import BytesIO

st.set_page_config(
    page_title="Bank Sampah",
    page_icon="♻️"
)

# Judul aplikasi
st.title("Aplikasi Pencatatan Bank Sampah")
st.markdown("---")

# Menu pilihan
st.sidebar.title("Pilihan Menu")

menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Beranda", "Input Sampah", "Data Sampah", "Riwayat"]
)

# Menyimpan data sementara
if "data_sampah" not in st.session_state:
    st.session_state.data_sampah = []

# Fungsi menghitung total harga
def hitung_total(berat, harga):
    total = berat * harga
    return total

# Fungsi membuat file Excel
def buat_excel(data):
    tabel = pd.DataFrame(data)

    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        tabel.to_excel(writer, index=False, sheet_name="Data Sampah")

    return output.getvalue()


# HALAMAN BERANDA
if menu == "Beranda":
    st.header("Selamat Datang di Bank Sampah")

    st.write(
        "Bank Sampah merupakan aplikasi untuk mencatat "
        "sampah yang dapat didaur ulang."
    )

    st.write(
        "Aplikasi ini membantu masyarakat mengelola sampah "
        "agar lebih teratur dan memiliki nilai ekonomi."
    )

    st.subheader("Jenis Sampah yang Dapat Disetorkan")
    st.write("♻️ Plastik")
    st.write("📄 Kertas")
    st.write("📦 Kardus")
    st.write("🥫 Kaleng")
    st.write("🍾 Botol Kaca")


# HALAMAN INPUT SAMPAH
elif menu == "Input Sampah":
    st.header("Input Data Sampah")

    st.write("Masukkan data sampah yang ingin disetorkan.")

    nama = st.text_input("Masukkan Nama Penyetor")

    jenis = st.selectbox(
        "Pilih Jenis Sampah",
        ["Plastik", "Kertas", "Kardus", "Kaleng", "Botol Kaca"]
    )

    berat = st.number_input(
        "Masukkan Berat Sampah (Kg)",
        min_value=0.0,
        step=0.5
    )

    harga = st.number_input(
        "Masukkan Harga per Kg (Rp)",
        min_value=0,
        value=3000
    )

    total = hitung_total(berat, harga)

    st.write("Total Harga = Berat × Harga per Kg")
    st.write(f"Total Harga Sampah: Rp{total:,.0f}")

    if st.button("Simpan Data"):
        if nama.strip() != "" and berat > 0:
            data_baru = {
                "Nama": nama,
                "Jenis Sampah": jenis,
                "Berat (Kg)": berat,
                "Harga per Kg": harga,
                "Total Harga": total
            }

            st.session_state.data_sampah.append(data_baru)

            st.success("Data berhasil disimpan!")

        else:
            st.warning("Nama dan berat sampah harus diisi.")


# HALAMAN DATA SAMPAH
elif menu == "Data Sampah":
    st.header("Data Sampah")

    st.write("Berikut daftar sampah yang sudah disetorkan.")

    if len(st.session_state.data_sampah) > 0:

        tabel = pd.DataFrame(st.session_state.data_sampah)

        tabel.index = range(1, len(tabel) + 1)
        tabel.index.name = "No"

        st.dataframe(tabel, use_container_width=True)

        # Membuat file Excel
        file_excel = buat_excel(st.session_state.data_sampah)

        st.download_button(
            label="Download Data ke Excel",
            data=file_excel,
            file_name="data_bank_sampah.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    else:
        st.info("Belum ada data sampah.")


# HALAMAN RIWAYAT
elif menu == "Riwayat":
    st.header("Riwayat Penyetoran")

    if len(st.session_state.data_sampah) > 0:

        tabel = pd.DataFrame(st.session_state.data_sampah)

        tabel.index = range(1, len(tabel) + 1)
        tabel.index.name = "No"

        st.subheader("Riwayat Data Penyetoran")

        st.dataframe(tabel, use_container_width=True)

        # Ringkasan data
        total_berat = sum(
            item["Berat (Kg)"]
            for item in st.session_state.data_sampah
        )

        total_harga = sum(
            item["Total Harga"]
            for item in st.session_state.data_sampah
        )

        st.divider()

        st.subheader("Ringkasan Penyetoran")

        st.write("Jumlah transaksi:", len(tabel))
        st.write("Total berat sampah:", total_berat, "Kg")
        st.write(f"Total nilai sampah: Rp{total_harga:,.0f}")

        # Download riwayat ke Excel
        file_excel = buat_excel(st.session_state.data_sampah)

        st.download_button(
            label="Download Riwayat ke Excel",
            data=file_excel,
            file_name="riwayat_bank_sampah.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    else:
        st.info("Belum ada riwayat penyetoran.")