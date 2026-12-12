import streamlit as st
import pandas as pd
 
days = ["1 Пн", "2 Вт", "3 Ср", "4 Чт", "5 Пт", "6 Сб", "7 Вс"]
temps = [12, 15, 14, 18, 20, 17, 13]
 
df = pd.DataFrame({"Температура": temps}, index=days)
 
st.title("Температура за неделю")
st.bar_chart(df)