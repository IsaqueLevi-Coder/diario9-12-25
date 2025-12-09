import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import re

# Título e subtítulo em Html

st.markdown("<h1 style='text-align:center; color:#7E57C2;'>𓆩♡𓆪 Sistema de Saúde Emocional "
"</h1>", unsafe_allow_html=True)
st.markdown("<hr style='border: 2px solid #7E57C2; border-radius: 5px;'>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:20px; color:#E0E0E0;'>𝑨𝒄𝒐𝒎𝒑𝒂𝒏𝒉𝒆 𝒔𝒆𝒖 𝒉𝒖𝒎𝒐𝒓, 𝒄𝒖𝒊𝒅𝒆 𝒅𝒂 𝒔𝒖𝒂 𝒎𝒆𝒏𝒕𝒆 𝒆 𝒆𝒗𝒐𝒍𝒖𝒂 𝒕𝒐𝒅𝒐𝒔 𝒐𝒔 𝒅𝒊𝒂𝒔 .</p>", unsafe_allow_html=True)


# Banco de dados simples (salvo na sessão).

# Caso não haja a chave "registros" no st.session_state cria uma chave "registros" como uma lista.
if "registros" not in st.session_state:
    st.session_state.registros = []

# Salva o espaço para o nome do usuário no st.session_state.
if "usuario_nome" not in st.session_state:
    st.session_state.usuario_nome = None

# Caso haja um nome na chave usuario_nome, exibe a mensagem.
if st.session_state.usuario_nome:
    st.info("Use o menu lateral para navegar.")



# Menu lateral:

# Caso não haja um valor para a chave "usuario_nome" define a pagina como "Cadastro" e exibe a mensagem sobre o menu.
if st.session_state.usuario_nome is None:
    pagina = "Cadastro"
    st.sidebar.warning("Faça o cadastro para liberar o menu.")

# Caso contrário, atribui a página o valor da barra lateral e das opções de páginas.
else:
    pagina = st.sidebar.selectbox(
        "Navegar",
        ["Cadastro", "Registro", "Listagem", "Cálculos", "Gráfico", "Sobre"],
        key="menu_principal"
    )

# Função para cadastrar:
def cadastro_usuario():
    st.title("Cadastro")

    if st.session_state.usuario_nome:
        st.success(f"Você está cadastrado(a) como: **{st.session_state.usuario_nome}**.")
        st.info("Para alterar o nome, você deve limpar o cache do navegador ou reiniciar a sessão.")
        return

    nome = st.text_input(label= "Faça o seu cadastro:",
                 placeholder= "Somente letras, espaços e acentos",
                 max_chars=200)
    
    email = st.text_input(label= "Insira o seu e-mail",
                          placeholder= "exemplo@dominio.com")
    
    senha = st.text_input(label= "Insira a sua senha",
                          placeholder= "",
                          type= "password")
    
    senha2 = st.text_input(label= "Confirme a sua senha",
                           placeholder= "",
                           type= "password")
    

    if st.button("Cadastrar"):
        crctaceitos = r"^[a-zA-Z\sáéíóúÁÉÍÓÚãõçÇâêîôûÂÊÎÔÛ]*$"
        padrao_email = r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,20}$"

        if not nome.strip():
            st.error("Por favor, insira um nome para cadastrar.")
        elif not re.match(crctaceitos, nome):
            st.error("Nome inválido. Por favor, tente novamente.")
        elif not email.strip():
            st.error("Por favor, insira um e-mail para cadastrar.")
        elif not re.match(padrao_email, email):
            st.error("E-mail inválido. Por favor, siga o padrão exemplo@dominio.com")
        elif not senha.strip():
            st.error("Por favor insira uma senha para cadastrar.")
        elif not senha2.strip():
            st.error("Por favor confirme a sua senha.")
        elif not senha2 == senha:
            st.error("A senha não é igual a senha anterior.")
        else:
            st.session_state.usuario_nome = nome.strip()
            st.session_state.usuario_email = email.strip()
            st.session_state.usuario_senha = senha

            st.rerun()

    if st.session_state.usuario_nome:
        st.info("Use o menu lateral para navegar.")

    

# Função para registrar

def cadastrar_registro():
    st.subheader("Registrar humor do dia")

    data = st.date_input("Data do registro", datetime.today())
    humor = st.selectbox("Humor do dia", ["Feliz", "Neutro", "Triste"])
    nota = st.text_area("Observações (opcional)")

    if st.button("Salvar registro"):
        novo = {
            "data": data.strftime("%d/%m/%Y"),
            "humor": humor,
            "nota": nota
        }

        st.session_state.registros.append(novo)
        st.success("Registro salvo com sucesso!")

# LISTAGEM
# ---------------------------
def listar_registros():
    st.subheader("Lista de registros")

    if len(st.session_state.registros) == 0:
        st.info("Nenhum registro encontrado.")
        return

    df = pd.DataFrame(st.session_state.registros)
    st.dataframe(df)

# CÁLCULOS
# ---------------------------
def calcular():
    st.subheader("Cálculos de humor")

    if len(st.session_state.registros) == 0:
        st.info("Nenhum registro disponível.")
        return

    df = pd.DataFrame(st.session_state.registros)

    contagem = df["humor"].value_counts()

    st.write("### Contagem de dias por humor:")
    st.write(contagem)

# GRÁFICO
# ---------------------------
def grafico():
    st.subheader("Gráfico de humor ao longo do tempo")

    registros = st.session_state.registros
    if not registros:
        st.info("Nenhum registro disponível.")
        return

    df = pd.DataFrame(registros)

    df["data"] = pd.to_datetime(df["data"], format= "%d-%m-%Y", errors="coerce")
    df = df.dropna(subset=["data"]).sort_values("data")

    if df.empty:
        st.info("Nenhuma data válida para exibir no gráfico.")
        return

    mapa = {"Triste": 0, "Neutro": 1, "Feliz": 2}
    df["humor_valor"] = df["humor"].map(mapa)
    df = df.dropna(subset=["humor_valor"])

    if df.empty:
        st.info("Nenhum humor válido para exibir no gráfico.")
        return

    import matplotlib.dates as mdates

    # Cores do tema
    cor_linha = "#7E57C2"
    cor_ponto = "#B89CE3"
    cor_texto = "#E0E0E0"
    cor_grade = "#B89CE355"
    fundo = "#1E1E1E"

    fig, ax = plt.subplots(figsize=(10, 4))
    fig.patch.set_facecolor(fundo)
    ax.set_facecolor(fundo)

    ax.plot(df["data"], df["humor_valor"], marker="o",
            color=cor_linha, markerfacecolor=cor_ponto, linewidth=2)

    ax.set_yticks([0, 1, 2])
    ax.set_yticklabels(["Triste", "Neutro", "Feliz"], color=cor_texto)

    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m/%Y"))
    ax.xaxis.set_major_locator(mdates.DayLocator(interval= 1))

    fig.autofmt_xdate(rotation=45)
    ax.tick_params(colors=cor_texto)

    ax.set_xlabel("Data", color=cor_texto)
    ax.set_ylabel("Humor", color=cor_texto)
    ax.set_title("Humor ao longo do tempo", color=cor_texto, fontsize=14, fontweight="bold")

    # Grade suave combinando com o tema
    ax.grid(color=cor_grade, linestyle="--", linewidth=0.7, alpha=0.4)

    st.pyplot(fig)
    plt.close(fig)


# SOBRE
# ---------------------------
def sobre():
    st.subheader("Sobre o Sistema")
    st.write("""
    **Sistema de Saúde Emocional**
    
    Funções disponíveis:  
    • Cadastro de humor diário  
    • Listagem dos registros  
    • Contagem de humores  
    • Gráfico temporal  
    """)

# ROTAS DAS PÁGINAS
# ---------------------------
if pagina == "Registro":
    cadastrar_registro()

elif pagina == "Cadastro":
    cadastro_usuario()

elif pagina == "Listagem":
    listar_registros()

elif pagina == "Cálculos":
    calcular()

elif pagina == "Gráfico":
    grafico()

elif pagina == "Sobre":
    sobre()


