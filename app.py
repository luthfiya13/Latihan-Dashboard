#Import Library
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

#Pengaturan Halaman
st.set_page_config(page_title="Dashboard Penjualan", layout="wide")
st.title("Dashboard Penjualan")
st.caption("Sales Performance Analysis | Januari-Juni 2026")

#Membaca data excel

file = Path(_file_).parent / "13. Data Penjualan (Latihan).xlsx"
@st.cache_data
def load_data():
waktu = pd.read_excel(file, sheet_name="Dimensi Waktu")

#Membaca data excel
file = Path(_file_).parent / "13. Data Penjualan (Latihan).xlsx"
@st. cache_data
def load_data():
waktu = pd. read_excel(file, sheet_name="Dimensi Waktu")
produk = pd. read_excel(file, sheet_name="Dimensi Produk")
cabang = pd. read_excel(file, sheet_name="Dimensi Cabang")
fakta = pd. read_excel(file, sheet_name="Fakta Penjualan")
#Menggabungkan Tabel
data = fakta.merge(waktu, on="ID Waktu", validate="many_to_one")
data = data.merge(produk, on="ID Produk", validate="many_to_one")
data = data.merge(cabang, on="ID Cabang", validate="many_to_one")
return data
data = load_data()
#Membuat Filter Dashboard
col1, col2 = st.columns(2)
pilih_cabang = col1.selectbox("Pilih Cabang", ["Semua"] + sorted(data ["Nama_Cabang"]. unique(). tolist()))
pilih_kategori = col2.selectbox("Pilih Kategori", ["Semua"] + sorted(data["Kategori"].unique().tolist()))
df = data.copy()
if pilih_cabang != "Semua":df = df[df["Nama_Cabang"] == pilih_cabang]
if pilih_kategori != "Semua":df = df[df["Kategori"] == pilih_kategori]
# Agregasi Penjualan Dalam Bulan
bulanan = df.groupby("Bulan", as_index=False) ["Total Penjualan"].sum()
bulanan = bulanan.sort_values("Bulan")
bulanan["Bulan"] = bulanan["Bulan"].str.split("-").str[-1]
bulanan["Penjualan (Juta)"] = (bulanan["Total Penjualan"] / 1000000)

# Agregasi Penjualan per Produk
per_produk = df.groupby("Nama Produk", as_index=False) ["Total Penjualan"].sum()
per_produk["Penjualan (Juta)"] = (per_produk["Total Penjualan"] / 1000000)
