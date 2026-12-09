import streamlit as st
from datetime import date

st.title("Streamlit практикалық жұмыс")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. Жеке мәлімет парағы",
    "2. Жас есептегіш",
    "3. Температура",
    "4. Баға калькуляторы",
    "5. Тауар құны",
])

# 1-тапсырма. Жеке ақпарат парағы
with tab1:
    st.header("Жеке ақпарат парағы")
    name = st.text_input("Аты-жөніңіз", key="name")
    group = st.text_input("Оқу тобы", key="group")
    major = st.text_input("Мамандығы", key="major")

    if st.button("Көрсету", key="btn1"):
        st.write(f"Аты-жөні: {name}")
        st.write(f"Тобы: {group}")
        st.write(f"Мамандығы: {major}")

# 2-тапсырма. Жас есептегіш
with tab2:
    st.header("Жас есептегіш")
    birth_year = st.number_input(
        "Туған жылыңыз", min_value=1900, max_value=2026, value=2005, step=1, key="year"
    )

    if st.button("Есептеу", key="btn2"):
        age = date.today().year - birth_year
        st.success(f"Сіздің жасыңыз шамамен {age}.")

# 3-тапсырма. Температураны түрлендіру
with tab3:
    st.header("Цельсий → Фаренгейт")
    celsius = st.number_input("Температура (°C)", value=0.0, key="celsius")

    if st.button("Түрлендіру", key="btn3"):
        fahrenheit = celsius * 9 / 5 + 32
        st.success(f"{celsius}°C = {fahrenheit}°F")

# 4-тапсырма. Баға калькуляторы
with tab4:
    st.header("Баға калькуляторы")
    grade1 = st.number_input("1-пән бағасы", min_value=0, max_value=100, value=0, key="g1")
    grade2 = st.number_input("2-пән бағасы", min_value=0, max_value=100, value=0, key="g2")
    grade3 = st.number_input("3-пән бағасы", min_value=0, max_value=100, value=0, key="g3")

    if st.button("Орташасын есептеу", key="btn4"):
        average = (grade1 + grade2 + grade3) / 3
        st.success(f"Орташа баға: {round(average, 2)}")

# 5-тапсырма. Тауар құнын есептеу
with tab5:
    st.header("Тауар құнын есептеу")
    price = st.number_input("Бір данасының бағасы", min_value=0.0, value=0.0, key="price")
    quantity = st.number_input("Саны", min_value=1, value=1, step=1, key="qty")

    if st.button("Есептеу", key="btn5"):
        total = price * quantity
        st.success(f"Жалпы құны: {total}")