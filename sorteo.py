import random
import json
import os
import streamlit as st

st.set_page_config(page_title="🎁 Intercambio Familiar Familia Muñoz  🎁", page_icon="🎄")

# Lista de participantes
personas = [
    "Frander", "Beberlyn", "Norma", "Carlos", "Dayana",
    "Ingrid", "Fabiola", "Anyeli", "Luis", "Emanuel", "Danira",
    "Ayleen", "Ady", "Diego", "Lino", "Daniel", "Mary",
    "Karla", "Wilson", "Raquel", "Lucy", "Rodrygo", "Henrry",
    "Ariany", "Carolina", "Chuy", "Iris", "Lupita"
]

# Excepciones
excepciones = {
    "Dayana": ["Carlos", "Ingrid", "Fabiola", "Anyeli"],
    "Carlos": ["Dayana", "Ingrid", "Fabiola", "Anyeli"],
    "Ingrid": ["Carlos", "Dayana", "Fabiola", "Anyeli"],
    "Fabiola": ["Carlos", "Dayana", "Ingrid", "Anyeli"],
    "Anyeli": ["Carlos", "Dayana", "Fabiola", "Ingrid"],
    "Ayleen": ["Luis", "Emanuel", "Ady", "Danira"],
    "Danira": ["Luis", "Emanuel", "Ady", "Ayleen"],
    "Ady": ["Luis", "Emanuel", "Danira", "Ayleen"],
    "Emanuel": ["Luis", "Danira", "Ady", "Ayleen"],
    "Luis": ["Danira", "Emanuel", "Ady", "Ayleen"],
    "Lino": ["Diego", "Karla", "Daniel", "Mary"],
    "Diego": ["Lino", "Karla", "Daniel", "Mary"],
    "Karla": ["Lino", "Diego", "Daniel", "Mary"],
    "Daniel": ["Lino", "Karla", "Diego", "Mary"],
    "Mary": ["Lino", "Karla", "Daniel", "Diego"],
    "Henrry": ["Ariany", "Chuy", "Carolina"],
    "Ariany": ["Henrry", "Chuy", "Carolina"],
    "Carolina": ["Chuy", "Henrry", "Ariany"],
    "Chuy": ["Carolina", "Henrry", "Ariany"],
    "Wilson": ["Raquel", "Rodrygo", "Lucy"],
    "Raquel": ["Wilson", "Rodrygo", "Lucy"],
    "Rodrygo": ["Raquel", "Wilson", "Lucy"],
    "Lucy": ["Raquel", "Rodrygo", "Wilson"],
    "Norma": ["Frander", "Beberlyn"],
    "Frander": ["Norma", "Beberlyn"],
    "Beberlyn": ["Norma", "Frander"],
    "Iris": ["Lupita"],
    "Lupita": ["Iris"],
}

RESULT_FILE = "resultado.json"

def generar_intercambio(personas, excepciones):
    while True:
        receptores = personas[:]
        random.shuffle(receptores)
        pares = {}
        valido = True
        usados = set()

        for dador, receptor in zip(personas, receptores):
            if receptor == dador or receptor in excepciones.get(dador, []):
                valido = False
                break
            if receptor in usados:
                valido = False
                break
            usados.add(receptor)
            pares[dador] = receptor

        if valido:
            return pares

# --- Guardar/leer el sorteo ---
def cargar_resultado():
    if os.path.exists(RESULT_FILE):
        with open(RESULT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        resultado = generar_intercambio(personas, excepciones)
        with open(RESULT_FILE, "w", encoding="utf-8") as f:
            json.dump(resultado, f, ensure_ascii=False, indent=2)
        return resultado

resultado = cargar_resultado()

# --- Interfaz Streamlit ---
st.title("🎄 Intercambio Familiar 🎁")
st.markdown("Introduce tu nombre para saber a quién te toca regalarle:")

nombre = st.text_input("Tu nombre:")

if st.button("Ver resultado 🎁"):
    if nombre not in personas:
        st.error("❌ Nombre no encontrado. Escribe exactamente como aparece en la lista.")
    else:
        receptor = resultado[nombre]
        st.success(f"🎁 {nombre}, te toca regalarle a **{receptor}** 🎉")

st.markdown("---")
st.caption("Desarrollado por Frander Dubiel 🧠")
