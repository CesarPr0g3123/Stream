import streamlit as st

st.title('Meu Primeiro App com Streamlit')
st.write('Olá, mundo! Este é meu primeiro aplicativo com Streamlit.')

nome = st.text_input("Qual é seu nome: ")
idade = st.slider("Quantos anos você tem?", 1, 50, +99)

st.write(f"FALA COMIGO {nome}")
st.write(f"Você tem {idade} anos")