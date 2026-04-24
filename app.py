import streamlit as st
import streamlit.components.v1 as components
import json

st.title("Manip - Manipulador de Texto")

texto = st.text_area("Cole seu texto aqui")

opcao = st.selectbox(
    "Escolha uma ação",
    ["Maiúsculo", "Minúsculo", "Primeira letra maiúscula",
     "Primeira letra após ponto maiúscula", "Remover espaços em branco"]
)

if opcao == "Maiúsculo":
    resultado = texto.upper()
elif opcao == "Minúsculo":
    resultado = texto.lower()
elif opcao == "Primeira letra maiúscula":
    resultado = texto.capitalize()
elif opcao == "Primeira letra após ponto maiúscula":
    resultado = '. '.join(
      [i.strip().capitalize() for i in texto.split('.') if i.strip()])
    if texto.endswith('.'):
        resultado += '.'
elif opcao == "Remover espaços em branco":
    resultado = texto.strip()

st.text_area("Resultado", resultado)

resultado_js = json.dumps(resultado)

components.html(f"""
    <button onclick='navigator.clipboard.writeText({resultado_js})'
    style="border-radius: 5px; padding: 10px 20px; background-color: #4CAF50;
    color: white; border: none; cursor: pointer;">
        Copiar resultado
    </button>
""", height=50)
