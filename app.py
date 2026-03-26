import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore

# Configuração da Página e Ícone
st.set_page_config(page_title="Ranking Maranata", page_icon="🏆", layout="wide")

# Inicializar Firebase (Evita erro de duplicidade)
if not firebase_admin._apps:
    cred = credentials.Certificate("seu-arquivo-firebase.json")
    firebase_admin.initialize_app(cred)

db = firestore.client()

st.title("🛡️ Sistema de Ranking - Clube Maranata")

# Criando as Abas
tab1, tab2, tab3 = st.tabs(["🏘️ Unidades", "🧒 Desbravadores", "👔 Conselheiros"])

with tab1:
    st.header("Ranking de Unidades")
    # O código que já funciona para as unidades entra aqui
    # ...

with tab2:
    st.header("Top 10 Desbravadores")
    st.write("Em breve: Pontuação individual dos membros!")
    # Aqui vamos puxar da coleção 'desbravadores' depois

with tab3:
    st.header("Pontuação da Liderança")
    st.write("Acompanhe o desempenho dos conselheiros.")

st.sidebar.markdown("---")
if st.sidebar.button("🔄 Atualizar Dados"):
    st.rerun()