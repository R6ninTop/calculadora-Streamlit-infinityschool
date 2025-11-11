import streamlit as st 

st.header("Bem vindo a pagina de Somatoria")

# sm = st.checkbox("Clique para abrir somatoria")
# if sm:
#     set.subheader("Você entrou no sistema ")
#     numb1 = st.number_input("Digite o primeiro numero para somar: ")
#     numb2 = st.number_input("Digite o segundo numero para somar: ")
#     resultado = numb1 + numb2
#     st.button("Ver resultado", type="primary")
#     if st.button("Ver resultado"):
#         st.write(resultado)

# entrars = st.text_input("Digite o sistema que deseja fazer")
# match entrars:
#     case "S":
#         st.subheader("Você entrou no sistema ")
#         numb1 = st.number_input("Digite o primeiro numero para somar: ")
#         numb2 = st.number_input("Digite o segundo numero para somar: ")
#         resultado = numb1 + numb2
#         if st.button("Ver resultado"):
#             st.write(resultado)

# options = st.multiselect(
#     "Escolha sua ação matematica"
#     ["Somatoria", "Multiplicação", "Divisão", "Subtração"],
#     max_selections=5,
#     accept_new_options=True,
# )

# st.write("You selected:", options)

options = st.multiselect(
    "Escolha sua ação matematica",
    ["Somatoria", "Multiplicação", "Divisão", "Subtração"],
    max_selections=1,
    accept_new_options=True,
)

st.write("You selected:", options)
sm = options + "Somatoria"
if sm:
    st.title("Mensagem teste") 
st.select_slider