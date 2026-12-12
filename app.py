import streamlit as st
import pandas as pd

df = pd.DataFrame({name: ["aarun", "brian", "charlie", "david", "edward"], 
                   age: [25, 30, 35, 40, 45]})
st.write(df)
st.dataframe(df)