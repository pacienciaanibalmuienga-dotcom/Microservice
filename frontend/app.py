
import streamlit as st,requests
GATEWAY="http://gateway"
st.title("Microservices Dev Platform")

st.header("Criar Aluno")
nome=st.text_input("Nome")
curso=st.text_input("Curso")
if st.button("Criar"):
    requests.post(f"{GATEWAY}/alunos",json={"nome":nome,"curso":curso})
    st.success("Aluno criado")

st.header("Alunos")
st.table(requests.get(f"{GATEWAY}/alunos").json())

st.header("Logs")
st.code("docker logs alunos | cursos | frontend")
