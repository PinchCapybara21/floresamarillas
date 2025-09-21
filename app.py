import streamlit as st

st.set_page_config(
    page_title="Una pregunta muy importante",
    page_icon="💐",
    layout="centered",
)
st.title("Una pregunta muy importante")
st.write("¿Me amas tanto como lo hgao yo?")

respuestas = st.radio("Elige una opción:", ["elige una opción" , "si", "claro que si"],
                      index=0, horizontal=True)

if respuestas != "elige una opción":
    st.success("Ya lo sabía, te amo mucho 💖")
    st.image("flores.png", caption="Es creado por ia no juzgues la imagen jeje", 
             use_container_width =True)
    st.balloons()
    st.snow()
