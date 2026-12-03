import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Estimador Salarial - IBM HR", layout="centered")

st.title("Estimación de Ingreso Mensual (HR Analytics)")
st.write("Ingrese el perfil laboral del empleado para estimar su salario mensual justo en USD.")

modelo = joblib.load('modelo_salarios.pkl')
columnas = joblib.load('columnas_modelo.pkl')

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Edad (Age)", min_value=18, max_value=70, value=35)
    education = st.selectbox(
        "Nivel Educativo (Education)",
        options=[1, 2, 3, 4, 5],
        format_func=lambda x: {
            1: "1 - Below College",
            2: "2 - College",
            3: "3 - Bachelor",
            4: "4 - Master",
            5: "5 - Doctor"
        }[x],
        index=2
    )
    total_working_years = st.number_input("Años de experiencia total", min_value=0, max_value=50, value=10)
    years_at_company = st.number_input("Años en la empresa", min_value=0, max_value=50, value=5)
    years_in_role = st.number_input("Años en el cargo actual", min_value=0, max_value=50, value=3)

with col2:
    num_companies = st.number_input("Número de empresas anteriores", min_value=0, max_value=20, value=2)
    years_last_promo = st.number_input("Años desde última promoción", min_value=0, max_value=50, value=1)
    department = st.selectbox("Departamento", ["Research & Development", "Sales", "Human Resources"])
    education_field = st.selectbox("Área de estudio", ["Life Sciences", "Medical", "Marketing", "Other"])

if st.button("Calcular Ingreso Mensual Estimado", type="primary"):
    input_data = pd.DataFrame({
        'Age': [age],
        'Education': [education],
        'TotalWorkingYears': [total_working_years],
        'YearsAtCompany': [years_at_company],
        'YearsInCurrentRole': [years_in_role],
        'NumCompaniesWorked': [num_companies],
        'YearsSinceLastPromotion': [years_last_promo],
        'Department': [department],
        'EducationField': [education_field]
    })

    input_encoded = pd.get_dummies(input_data, drop_first=True)
    input_final = input_encoded.reindex(columns=columnas, fill_value=0)

    prediccion = modelo.predict(input_final)[0]
    st.success(f"### Ingreso Mensual Estimado: **${prediccion:,.2f} USD**")
