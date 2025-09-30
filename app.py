import streamlit as st
import random

st.title("🧠 Resuelve la ecuación de primer grado")

# Generar la ecuación
if 'a' not in st.session_state:
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.x = random.randint(-10, 10)
    st.session_state.c = st.session_state.a * st.session_state.x + st.session_state.b

# Mostrar la ecuación
ecuacion = f"{st.session_state.a}x + ({st.session_state.b}) = {st.session_state.c}"
st.write(f"Resuelve la ecuación: **{ecuacion}**")

# Campo para ingresar respuesta
respuesta = st.text_input("Ingresa el valor de x (solo enteros):", "")

# Botón para verificar
if st.button("Verificar respuesta"):
    if respuesta.strip().lstrip('-').isdigit():
        if int(respuesta) == st.session_state.x:
            st.success("¡Respuesta correcta! 🎉")
            st.balloons()
        else:
            st.error("Respuesta incorrecta. Intenta de nuevo.")
    else:
        st.warning("Por favor, ingresa solo números enteros.")

# Botón para generar una nueva ecuación
if st.button("Nueva ecuación"):
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.x = random.randint(-10, 10)
    st.session_state.c = st.session_state.a * st.session_state.x + st.session_state.b
    st.experimental_rerun()
