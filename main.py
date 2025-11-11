import streamlit as st 



pages = {
    "Principal": [
        st.Page("pages/home.py", title="Home"),
        st.Page("pages/ipage.py", title="Informações"),
    ],
    "Paginas Matemaicas": [
        st.Page("pages/sopage.py", title="Somatoria"),
        st.Page("pages/subpage.py", title="Subtrair"),
        st.Page("pages/multpage.py", title="Multiplicar"),
        st.Page("pages/divpage.py", title="Divisão"),

    ],
}
pg = st.navigation(pages)
pg.run()

# pg = st.navigation({
#     st.Page("home.py", title="Home", icon="🏠"),
#     "Principal" : [Home, Informações],
#     "Outros" : [Calculadora]
# })

# page_home = st.Page("home.py")
# cpage = st.Page("cpage.py")
# ipage = st.Page("ipage.py")

# def main():
#     st.header("🏠| Home")
#     st.subheader("My Workspace")

# p = st.navigation([
#     st.Page("page1.py", title="First page", icon="🔥"),
#     st.Page(page2, title="Second page", icon=":material/favorite:"),
# ])
# p.run()

# st.
# st.sidebar.header("Principais")
# st.Page("Cco")
# st.page_link("pages/cpage.py", label="Configurações", icon="⚙")