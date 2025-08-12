
import streamlit as st
import pandas as pd
import datetime
import plotly.express as px

st.set_page_config(page_title="Controle Uber", page_icon="🚗", layout="centered")

st.title("🚗 Controle Uber – Ganhos, Gastos e Metas")

# Sessões para armazenar dados
if "dados" not in st.session_state:
    st.session_state.dados = pd.DataFrame(columns=["Data", "Ganhos", "Gastos"])

# Entrada de ganhos e gastos
st.subheader("Adicionar registro")
data = st.date_input("Data", datetime.date.today())
ganhos = st.number_input("Ganhos (R$)", min_value=0.0, step=0.01)
gastos = st.number_input("Gastos (R$)", min_value=0.0, step=0.01)

if st.button("Salvar"):
    novo = pd.DataFrame([[data, ganhos, gastos]], columns=["Data", "Ganhos", "Gastos"])
    st.session_state.dados = pd.concat([st.session_state.dados, novo], ignore_index=True)
    st.success("Registro adicionado!")

# Mostrar tabela
st.subheader("📋 Registros")
st.dataframe(st.session_state.dados)

# Meta diária
st.subheader("🎯 Meta diária")
meta = st.number_input("Defina sua meta diária (R$)", min_value=0.0, step=1.0)
if not st.session_state.dados.empty:
    hoje = datetime.date.today()
    ganhos_hoje = st.session_state.dados[st.session_state.dados["Data"] == pd.Timestamp(hoje)]["Ganhos"].sum()
    restante = meta - ganhos_hoje
    if restante > 0:
        st.warning(f"Faltam R$ {restante:.2f} para bater a meta.")
    else:
        st.success("Meta diária atingida! 🎉")

# Gráfico
if not st.session_state.dados.empty:
    st.subheader("📊 Ganhos vs Gastos")
    df_plot = st.session_state.dados.melt(id_vars=["Data"], value_vars=["Ganhos", "Gastos"], var_name="Tipo", value_name="Valor")
    fig = px.bar(df_plot, x="Data", y="Valor", color="Tipo", barmode="group",
                 color_discrete_map={"Ganhos": "green", "Gastos": "red"})
    st.plotly_chart(fig, use_container_width=True)
