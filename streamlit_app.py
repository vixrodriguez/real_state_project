import streamlit as st
import pandas as pd

st.set_page_config(
    layout="wide",
    page_title="Análisis de Sector Inmobiliario",
    page_icon="assets/logo.png"
)

st.sidebar.title("Filtros")

# SIDEBAR ==============================================================================

cities = ["Guayaquil", "Quito", "Manta"]

with st.sidebar:
    city_selected = st.multiselect(
        label="Ciudades disponibles",
        options=cities,
        placeholder="Escoja la ciudad",
    )

# DATAFRAME LOAD ======================================================================

df = pd.read_csv("houses.csv")

if city_selected:
    filas_seleccionadas = df["CITY"].isin(city_selected)
    df = df[filas_seleccionadas]

max_price = int(df["PRICE_USD"].max())


# SIDEBAR 2 ===========================================================================

with st.sidebar:
    min_value, max_value = st.slider(
        label="Rango de precios",
        min_value=0,
        max_value=max_price,
        value=(0, max_price),
        step=10000
    )

df = df[
    (df["PRICE_USD"] >= min_value) &
    (df["PRICE_USD"] <= max_value)
]

total_properties = len(df)
average_price = df["PRICE_USD"].mean()
median_price = df["PRICE_USD"].median()
average_area = df["CONSTRUCTION_AREA_SQM"].mean()

# PAGE ================================================================================

st.title("Análisis de Sector Inmobiliario")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total de propiedad",
        value=total_properties
    )

with col2:
    st.metric(
        label="Precio promedio",
        value=f"$ {average_price:,.2f}"
    )

with col3:
    st.metric(
        label="Mediana de precio",
        value=f"$ {median_price:,.2f}"
    )

with col4:
    st.metric(
        label="Área promedio",
        value=f"{average_area:,.2f} m²"
    )

col_map, col_df = st.columns(2)

# df = pd.DataFrame(
#     {
#         "latitude": [-2.19616],
#         "longitude": [-79.88621]
#     }
# )


with col_map:
    st.map(df)


with col_df:
    st.dataframe(
        df,
        hide_index=True,
        column_config={
            "ID": None,
            "TYPE": None,
            "LATITUDE": None,
            "LONGITUDE": None,
            "CITY": "Ciudad",
            "PRICE_USD": st.column_config.NumberColumn(
                label="Precio",
                format="$ %d",
            ),
            "LINK": st.column_config.LinkColumn(
                label="Vinculo",
                display_text="Ver",
            )
        }
    )