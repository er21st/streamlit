import streamlit as st
import pandas as pd
 
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
temps = [12, 15, 14, 18, 20, 17, 13]
 
df = pd.DataFrame({"Температура": temps}, index=days)
 
st.title("Температура за неделю")
st.line_chart(df)

