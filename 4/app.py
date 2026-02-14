import streamlit as st
from PIL import Image, ImageDraw, ImageFont

st.title("🎨 Renk Şöleni")

@st.cache_resource
def resmi_yukle():
    return Image.open("M6L2/manzara.jpg")

orijinal_resim = resmi_yukle()
resim = orijinal_resim.copy()
draw = ImageDraw.Draw(resim)
font = ImageFont.truetype("M6L2/font.ttf", 50)

col1, col2 = st.columns(2)
with col1:
    mesaj = st.text_input("Mesajınız", "Renkli Hayat")
with col2:
    # GÖREV 1: Bir renk seçici (color_picker) oluşturun.
    # Varsayılan renk beyaz ("#FFFFFF") olsun.
    # İpucu: renk = st.color_picker("Renk Seç", "#FFFFFF")
    # BURAYA KOD GELECEK
    pass

# Sliderlar hazır verildi
x = st.slider("Yatay (X)", 0, resim.width - 200, 50)
y = st.slider("Dikey (Y)", 0, resim.height - 100, 50)

if mesaj:
    # GÖREV 2: draw.text içindeki fill="..." kısmını seçilen renge bağlayın.
    # Fonksiyonu tamamlayın: draw.text((x, y), mesaj, font=font, fill=renk)
    # BURAYA KOD GELECEK
    pass

st.image(resim)
