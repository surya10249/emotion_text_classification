import streamlit as st

st.header("Emotion Text Classification")
st.text_area("Enter the text")


with open("Vector.pkl","rb+")as file:
    vector=pickle.load(file)

st.header("Emotion Textr Classification")
text=st.text_input("Enter the text")

st.text(text)


