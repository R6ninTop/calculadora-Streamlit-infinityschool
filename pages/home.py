import streamlit as st 

st.header("Pagina principal")
st.subheader("My workspace")


vp = st.checkbox("Ver paginas")
if vp:
    st.title("Nossas paginas:")
    st.subheader("Paginas principais")
    st.page_link("pages/home.py", label="Home ", icon="🏠")
    st.page_link("pages/ipage.py",label="Informações", icon="📋")
    st.subheader("Paginas matematicas")
    st.page_link("pages/sopage.py", label="Pagina Somar ", icon="📝")
    st.page_link("pages/subpage.py", label="Pagina Subtrair ", icon="📝")
    st.page_link("pages/multpage.py", label="Pagina Multiplicação ", icon="📝")
    st.page_link("pages/divpage.py", label="Pagina Divisão ", icon="📝")
