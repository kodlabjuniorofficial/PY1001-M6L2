import streamlit as st
from PIL import Image, ImageDraw, ImageFont

st.title("🕹️ Yazıyı Yürütelim")

@st.cache_resource
def resmi_yukle():
    return Image.open("M6L2/manzara.jpg")

orijinal_resim = resmi_yukle()
resim = orijinal_resim.copy()
draw = ImageDraw.Draw(resim)
font = ImageFont.truetype("M6L2/font.ttf", 50)

mesaj = st.text_input("Mesajınız", "Gezgin Yazı")

# GÖREV 1: Yatay Konum (X) için bir slider oluşturun.
# Minimum 0, Maksimum resmin genişliği (resim.width) olsun.
# Taşmaması için maksimumdan 200 çıkarabilirsiniz: (resim.width - 200)
# İpucu: x_konum = st.slider("Yatay (X)", 0, resim.width - 200)
# BURAYA KOD GELECEK

# GÖREV 2: Dikey Konum (Y) için bir slider oluşturun.
# Maksimum: resim.height - 100
# BURAYA KOD GELECEK

if mesaj:
    # GÖREV 3: draw.text fonksiyonunda elle yazdığımız koordinatlar yerine
    # slider'dan gelen değişkenleri (x_konum, y_konum) kullanalım.
    # BURAYA KOD GELECEK
    pass

st.image(resim)
