#Netflix app: dashboard en Streamlit con
#Firestore  -> catálogo de películas (consultas y altas)
# PostgreSQL -> libro de visitas (Aiven)

import pandas as pd
import psycopg2
import streamlit as st
from google.cloud import firestore
from google.oauth2 import service_account

# 1 - conectamos con firestore
@st.cache_resource
def conectar_firestore():
    creds = service_account.Credentials.from_service_account_info(
        dict(st.secrets["firebase"])
    )
    return firestore.Client(credentials=creds, project=creds.project_id)

# 2 - leemos las peliculas
@st.cache_data
def cargar_filmes():
    db = conectar_firestore()
    docs = db.collection("movies").stream()
    lista = [doc.to_dict() for doc in docs]
    return pd.DataFrame(lista)

# 3 - funciones para consulta
def buscar_por_titulo(df, texto):
    return df[df["name"].str.contains(texto, case=False)]


def filtrar_por_director(df, director):
    return df[df["director"] == director]

# 4 - alta en firestore

def crear_filme(name, genre, director, company):
    db = conectar_firestore()
    db.collection("movies").add(
        {"name": name, "genre": genre, "director": director, "company": company}
    )
    cargar_filmes.clear()

# 5 - postgresql

def conectar_postgres():
    cfg = st.secrets["postgres"]
    return psycopg2.connect(
        host=cfg["host"],
        port=cfg["port"],
        user=cfg["user"],
        password=cfg["password"],
        dbname=cfg["dbname"],
        sslmode="require",
    )


def guardar_visita(email, comment):
    conn = conectar_postgres()
    cur = conn.cursor()
    cur.execute("INSERT INTO people (email, comment) VALUES (%s, %s)", (email, comment))
    conn.commit()
    conn.close()


def leer_visitas():
    conn = conectar_postgres()
    cur = conn.cursor()
    cur.execute("SELECT email, comment FROM people")
    datos = cur.fetchall()
    conn.close()
    return datos

# 6 - interfaz

st.title("Netflix app")
filmes = cargar_filmes()  # se llama al arrancar

# checkbox 
mostrar_todos = st.sidebar.checkbox("Mostrar todos los filmes")

# busqueda por título
titulo = st.sidebar.text_input("Título del filme :")
btn_buscar = st.sidebar.button("Buscar filmes")

# filtro por director
director = st.sidebar.selectbox("Seleccionar Director", filmes["director"].unique())
btn_director = st.sidebar.button("Filtrar director")

#nueva pelicula
st.sidebar.subheader("Nuevo filme")
nuevo_name = st.sidebar.text_input("Name:")
nuevo_company = st.sidebar.selectbox("Company", filmes["company"].unique())
nuevo_director = st.sidebar.selectbox("Director", filmes["director"].unique())
nuevo_genre = st.sidebar.selectbox("Genre", filmes["genre"].unique())
btn_crear = st.sidebar.button("Crear nuevo filme")

if btn_crear:
    crear_filme(nuevo_name, nuevo_genre, nuevo_director, nuevo_company)
    st.sidebar.success("Filme creado")

# libro de visitas
st.sidebar.subheader("Libro de visitas")
email = st.sidebar.text_input("email :")
comentario = st.sidebar.text_input("Comentario :")
btn_visita = st.sidebar.button("Registrar Visita")

if btn_visita:
    guardar_visita(email, comentario)
    st.sidebar.success("Visita registrada")

# ver visitas
btn_ver = st.sidebar.button("Ver visitas")
if btn_ver:
    visitas = leer_visitas()
    numero = 1
    for correo, texto in visitas:
        st.sidebar.write(f"{numero}.- {texto} | {correo}")
        numero = numero + 1

# Resultados en la pantalla principal
if btn_buscar:
    resultado = buscar_por_titulo(filmes, titulo)
    st.write("Total filmes mostrados :", len(resultado))
    st.dataframe(resultado)
elif btn_director:
    resultado = filtrar_por_director(filmes, director)
    st.write("Total filmes :", len(resultado))
    st.dataframe(resultado)
elif mostrar_todos:
    st.header("Todos los filmes")
    st.dataframe(filmes)