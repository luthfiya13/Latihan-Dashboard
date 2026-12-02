
# ==========================================
# 1. IMPORT LIBRARY
# ==========================================
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# ==========================================
# 2. PENGATURAN HALAMAN
# ==========================================
st.set_page_config(
    page_title="Dashboard Penjualan",
    layout="wide"
)

st.title("Dashboard Penjualan")
st.caption("Sales Performance Analysis | Januari-Juni 2026")


# ==========================================
# 3. MEMBACA DATA EXCEL
# ==========================================
file = Path(__file__).parent / "13. Data Penjualan (Latihan).xlsx"

@st.cache_data
def load_data():

    waktu = pd.read_excel(file, sheet_name="Dimensi Waktu")
    produk = pd.read_excel(file, sheet_name="Dimensi Produk")
    cabang = pd.read_excel(file, sheet_name="Dimensi Cabang")
    fakta = pd.read_excel(file, sheet_name="Fakta Penjualan")

    # Menggabungkan tabel
    data = fakta.merge(
        waktu,
        on="ID Waktu",
        validate="many_to_one"
    )

    data = data.merge(
        produk,
        on="ID Produk",
        validate="many_to_one"
    )

    data = data.merge(
        cabang,
        on="ID Cabang",
        validate="many_to_one"
    )

    return data


data = load_data()


# ==========================================
# 4. MEMBUAT FILTER DASHBOARD
# ==========================================
col1, col2 = st.columns(2)

pilih_cabang = col1.selectbox(
    "Pilih Cabang",
    ["Semua"] + sorted(data["Nama_Cabang"].dropna().unique().tolist())
)

pilih_kategori = col2.selectbox(
    "Pilih Kategori",
    ["Semua"] + sorted(data["Kategori"].dropna().unique().tolist())
)

# Menerapkan filter
df = data.copy()

if pilih_cabang != "Semua":
    df = df[df["Nama_Cabang"] == pilih_cabang]

if pilih_kategori != "Semua":
    df = df[df["Kategori"] == pilih_kategori]


# ==========================================
# 5. FUNGSI FORMAT ANGKA INDONESIA
# ==========================================
def format_angka(angka):
    return f"{angka:,.0f}".replace(",", ".")


# ==========================================
# 6. MEMBUAT KPI / SCORECARD
# ==========================================
total_penjualan = df["Total Penjualan"].sum()
total_unit = df["Jumlah Terjual"].sum()

col1, col2 = st.columns(2)

col1.metric(
    "Total Penjualan",
    "Rp " + format_angka(total_penjualan),
    border=True
)

col2.metric(
    "Jumlah Produk Terjual",
    format_angka(total_unit) + " unit",
    border=True
)


# ==========================================
# 7. AGREGASI PENJUALAN BULANAN
# ==========================================
bulanan = df.groupby(
    "Bulan",
    as_index=False
)["Total Penjualan"].sum()

bulanan = bulanan.sort_values("Bulan")

bulanan["Bulan"] = bulanan["Bulan"].str.split("-").str[-1]

bulanan["Penjualan (Juta)"] = (
    bulanan["Total Penjualan"] / 1000000
)


# ==========================================
# 8. AGREGASI PENJUALAN PER PRODUK
# ==========================================
per_produk = df.groupby(
    "Nama Produk",
    as_index=False
)["Total Penjualan"].sum()

per_produk["Penjualan (Juta)"] = (
    per_produk["Total Penjualan"] / 1000000
)

per_produk = per_produk.sort_values(
    "Penjualan (Juta)",
    ascending=False
)


# ==========================================
# 9. MEMBUAT GRAFIK
# ==========================================
col1, col2 = st.columns(2)


# Grafik 1: Line Chart
with col1:

    st.subheader("Tren Penjualan Bulanan")
    st.caption("Dalam juta rupiah")

    fig1 = px.line(
        bulanan,
        x="Bulan",
        y="Penjualan (Juta)",
        markers=True,
        text="Penjualan (Juta)"
    )

    fig1.update_traces(
        line_color="#4389cc",
        fill="tozeroy",
        fillcolor="rgba(67,137,204,0.12)",
        texttemplate="%{text:.1f}",
        textposition="top center",
        cliponaxis=False
    )

    fig1.update_layout(
        height=350,
        xaxis_title=None,
        yaxis_title=None,
        margin=dict(l=10, r=15, t=30, b=15),
        yaxis_rangemode="tozero"
    )

    st.plotly_chart(fig1, width="stretch")


# Grafik 2: Bar Chart
with col2:

    st.subheader("Penjualan per Produk")
    st.caption("Dalam juta rupiah")

    fig2 = px.bar(
        per_produk,
        x="Nama Produk",
        y="Penjualan (Juta)",
        text="Penjualan (Juta)"
    )

    fig2.update_traces(
        marker_color="#4389cc",
        texttemplate="%{text:.1f}",
        textposition="outside",
        cliponaxis=False
    )

    fig2.update_layout(
        height=350,
        xaxis_title=None,
        yaxis_title=None,
        margin=dict(l=10, r=15, t=30, b=15),
        yaxis_rangemode="tozero"
    )

    st.plotly_chart(fig2, width="stretch")


# ==========================================
# 10. MEMBUAT TABEL DETAIL PENJUALAN
# ==========================================
st.subheader("Detail Penjualan")

detail = df[
    [
        "Bulan",
        "Nama Produk",
        "Nama_Cabang",
        "Jumlah Terjual",
        "Total Penjualan"
    ]
].copy()

detail["Bulan"] = detail["Bulan"].str.split("-").str[-1]

detail.columns = [
    "Bulan",
    "Produk",
    "Cabang",
    "Unit",
    "Penjualan (Rp)"
]

detail["Penjualan (Rp)"] = (
    detail["Penjualan (Rp)"].map(format_angka)
)

st.dataframe(
    detail,
    hide_index=True,
    width="stretch"
)
