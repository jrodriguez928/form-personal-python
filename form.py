import streamlit as st

st.title("Formulario de registro estudiantil")

nombre = st.text_input("Nombre completo")
edad = st.number_input("Edad", min_value=0, max_value=80)
carrera = st.selectbox("Carrera", ["Ingenieria en Computación", "Diseño Web", "Tecnico en Informática"])
comentario = st.text_area("Comentario adicional (opcional)")

if st.button("Enviar"):
    st.write("###Datos registrados: ")
    st.write(f"Nombre completo: {nombre}")
    st.write(f"Edad: {edad}")
    st.write(f"Carrera seleccionada: {carrera}")
    st.write(f"Comentario: {comentario}")
    st.success("Formulario enviado con exito")