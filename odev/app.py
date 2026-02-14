import streamlit as st
from PIL import Image, ImageDraw, ImageFont

st.title("👑 Boyut Ustası (Ödev)")

# Resim Yükleme (Hazır)
@st.cache_resource
def resmi_yukle():
    return Image.open("M6L2/manzara.jpg")

orijinal_resim = resmi_yukle()
resim = orijinal_resim.copy()
draw = ImageDraw.Draw(resim)

# GÖREV 1: Yazı boyutu için bir slider oluşturun. (20 ile 150 arası)
# İpucu: boyut = st.slider("Yazı Boyutu", 20, 150, 50)
# BURAYA KOD GELECEK

# GÖREV 2: Fontu oluştururken '50' yerine slider'dan gelen 'boyut' değişkenini kullanın.
# font = ImageFont.truetype("M6L2/font.ttf", boyut)
# BURAYA KOD GELECEK

# Arayüz Elemanları (Hazır)
mesaj = st.text_input("Mesaj", "Büyüyen Yazı")
renk = st.color_picker("Renk", "#FFFFFF")
x = st.slider("X Konumu", 0, resim.width - 200, 50)
y = st.slider("Y Konumu", 0, resim.height - 100, 50)

if mesaj:
    # GÖREV 3: Yazıyı çizdir
    # Not: Font değişkenini yukarıda doğru tanımladıysanız burası çalışır.
    # draw.text((x, y), mesaj, font=font, fill=renk) # Aşağıdaki yorumu kaldırıp kodu açın!
    pass

st.image(resim)
