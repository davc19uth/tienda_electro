# 201710080097 - Milton Canales - Examen I Parcial

import streamlit as st
import pandas as pd
from datetime import date

# Título 
st.set_page_config(page_title="Electrodomésticos - MC", layout="wide")

st.title("Tienda de Electrodomésticos - Milton Canales")

# Datos de productos
productos = [
    {"Producto": "Refrigeradora Whirlpool", "Precio": 20000, "Categoría": "Línea Blanca"},
    {"Producto": "Lavadora Whirlpool", "Precio": 15000, "Categoría": "Línea Blanca"},
    {"Producto": "Secadora Whirlpool", "Precio": 13000, "Categoría": "Línea Blanca"},
    {"Producto": "Estufa Electrica RCA", "Precio": 17000, "Categoría": "Cocina"},
    {"Producto": "Microondas LG", "Precio": 3500, "Categoría": "Cocina"},
    {"Producto": "Cafetera Black & Decker", "Precio": 1600, "Categoría": "Cocina"},
    {"Producto": "Barra de Sonido Sony", "Precio": 4000, "Categoría": "Entretenimiento"},
    {"Producto": "Televisor Sony", "Precio": 12000, "Categoría": "Entretenimiento"},
    {"Producto": "Aire Acondicionado Samsumg", "Precio": 20000, "Categoría": "Climatización"},
]

df_productos = pd.DataFrame(productos)

# Filtrado de productos por precio
st.subheader("Productos")

precio_max = st.slider(
    "Filtrar productos por precio máximo:",
    min_value=int(df_productos["Precio"].min()),
    max_value=int(df_productos["Precio"].max()),
    value=int(df_productos["Precio"].max())
)

df_filtrado = df_productos[df_productos["Precio"] <= precio_max]

st.dataframe(df_filtrado, use_container_width=True)

# Selección de producto y cantidad
st.subheader("Selección de Producto")

producto_seleccionado = st.selectbox(
    "Seleccione un producto:",
    df_filtrado["Producto"].unique()
)

producto_info = df_productos[df_productos["Producto"] == producto_seleccionado].iloc[0]
precio_unitario = producto_info["Precio"]

cantidad = st.number_input(
    "Cantidad:",
    min_value=1,
    max_value=100,
    value=1
)

subtotal_producto = precio_unitario * cantidad

st.write(f"Precio Unitario: L {precio_unitario:,.2f}")
st.write(f"Subtotal: L {subtotal_producto:,.2f}")

# Datos del cliente
st.subheader("Información del Cliente")

nombre_cliente = st.text_input("Nombre: ")
identidad = st.text_input("Identidad / RTN: ")
fecha_factura = st.date_input("Fecha: ", value=date.today())

#Resumen de facturación
st.subheader("Datos de Facturación")

if st.button("Generar Factura"):
    if nombre_cliente == "" or identidad == "":
        st.error("Los datos del cliente son obligatorios.")
    else:
        isv = subtotal_producto * 0.15
        total_pagar = subtotal_producto + isv

        detalle_factura = pd.DataFrame({
            "Producto": [producto_seleccionado],
            "Cantidad": [cantidad],
            "Precio Unitario": [precio_unitario],
            "SubTotal": [subtotal_producto]
        })

        st.markdown("=========== Datos del Cliente ===========")
        st.write(f"Nombre: {nombre_cliente}")
        st.write(f"Identidad / RTN: {identidad}")
        st.write(f"Fecha: {fecha_factura}")

        st.markdown("=========== Detalle de Compra ===========")
        st.table(detalle_factura)

        st.markdown("TOTALES GENERALES")
        st.write(f"SubTotal: L {subtotal_producto:,.2f}")
        st.write(f"ISV (15%): L {isv:,.2f}")
        st.success(f"TOTAL: L {total_pagar:,.2f}")
