import streamlit as st
from PIL import Image, ImageDraw, ImageFont

st.title("💬 Canlı Mesajlaşma")

# HAZIRLIK: Resmi belleğe alıyoruz (Bilgisayarı yormamak için)
@st.cache_resource
def resmi_yukle():
    # Not: M6L2 klasöründen dosyayı açıyoruz.
    return Image.open("M6L2/manzara.jpg") 

orijinal_resim = resmi_yukle()
# Resmi kopyalıyoruz ki orijinali bozulmasın, her seferinde temiz tuval.
resim = orijinal_resim.copy()
draw = ImageDraw.Draw(resim)
font = ImageFont.truetype("M6L2/font.ttf", 50)

# GÖREV 1: Kullanıcıdan bir mesaj alalım.
# İpucu: mesaj = st.text_input("Etiket", "Varsayılan Yazı")
# BURAYA KOD GELECEK

# GÖREV 2: Eğer mesaj boş değilse (if mesaj:), resmin üzerine yazalım.
# Şimdilik sabit bir konuma (50, 50) yazalım
# İpucu: draw.text((50, 50), mesaj, font=font, fill="white")
# BURAYA KOD GELECEK

# GÖREV 3: Resmi görüntüleyelim
st.image(resim)
