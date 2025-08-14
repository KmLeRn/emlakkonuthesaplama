import streamlit as st
import matplotlib.pyplot as plt

st.title("Konut Birikimi")

yasbaslangıc = st.slider("Başlangıç Tarihi", 18, 40, 25)
yasbitis = st.slider("Bitiş Tarihi", 50, 90, 65)
aylıkbirikim = st.number_input("Aylık Birikiminiz", value=3000, step=500)
dairefiyat = st.number_input("Daire Fiyat", value=1250000, step=50000)
kirageliri = st.number_input("Kira Gelir", value=8000, step=500)
peşinatoran = st.slider("Peşin Oran", 10, 50, 20) / 100
kredivade = st.slider("Kredi Vade(yıl)", 5, 20, 15) * 12

pesinat = dairefiyat * peşinatoran
kredimiktar = dairefiyat - pesinat
kreditaksit = kredimiktar / kredivade
toplamay = (yasbitis - yasbaslangıc) * 12

nakit = 0
dairesayısı = 0
krediler = []
dairesayısıliste = []
nakitlistesi = []

for ay in range(1, toplamay + 1):
    nakit += aylıkbirikim
    nakit += dairesayısı * kirageliri

    yenikrediler = []
    for kalan in krediler:
        nakit -= kreditaksit
        if kalan > 1:
            yenikrediler.append(kalan - 1)
    krediler = yenikrediler

    while nakit >= pesinat:
        dairesayısı += 1
        nakit -= pesinat
        krediler.append(kredivade)

    dairesayısıliste.append(dairesayısı)
    nakitlistesi.append(nakit)

st.subheader("Sonuç")
st.write(f"Toplam daire sayısı: **{dairesayısı}**")
st.write(f"Kalan nakit: **{nakit:,.0f} ₺**")
st.write(f"Aylık toplam kira geliri: **{dairesayısı * kirageliri:,.0f} ₺**")

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(range(len(dairesayısıliste)), dairesayısıliste, label="Daire Sayısı", color="blue")
ax.set_xlabel("Ay")
ax.set_ylabel("Daire Sayısı")
ax.set_title("Zaman İçinde Daire Sayısı")
ax.legend()
st.pyplot(fig)

# Grafik: Nakit birikimi
fig2, ax2 = plt.subplots(figsize=(10, 5))
ax2.plot(range(len(nakitlistesi)), nakitlistesi, label="Nakit Birikimi", color="green")
ax2.set_xlabel("Ay")
ax2.set_ylabel("₺")
ax2.set_title("Zaman İçinde Nakit Birikimi")
ax2.legend()
st.pyplot(fig2)