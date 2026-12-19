import streamlit as st

st.title("FuelShare — Calculadora de gastos dunha viaxe en coche")
st.write(
    "Calcula o custo dunha viaxe en coche e reparte os gastos entre as persoas"
    " que viaxan."
)

distancia = st.number_input("Distancia (km)", min_value=0.0, value=100.0)
consumo = st.number_input(
    "Consumo do vehículo (L/100 km)", min_value=0.1, value=6.5
)
prezo_combustible = st.number_input(
    "Prezo do combustible (€/L)", min_value=0.0, value=1.60
)
tipo_viaxe = st.radio("Tipo de viaxe", ["Ida", "Ida e volta"], horizontal=True)


peaxes = st.number_input("Gastos de peaxes (€)", min_value=0.0, value=0.0)
aparcadoiro = st.number_input(
    "Gastos de aparcadoiro (€)", min_value=0.0, value=0.0
)
persoas = st.slider("Número de persoas", 1, 15, 2)

distancia_total = distancia * 2 if tipo_viaxe == "Ida e volta" else distancia
custo_combustible = (distancia_total * consumo / 100) * prezo_combustible
custo_total = custo_combustible + peaxes + aparcadoiro
custo_por_persoa = custo_total / persoas

st.divider()
st.metric("Custo total", f"{custo_total:.2f} €")
st.metric("Custo por persoa", f"{custo_por_persoa:.2f} €")


st.divider()
st.subheader("Desglose gráfico de gastos")

gastos_grafica = {
    "Combustible": custo_combustible,
    "Peaxes": peaxes,
    "Aparcadoiro": aparcadoiro,
}
st.bar_chart(gastos_grafica)