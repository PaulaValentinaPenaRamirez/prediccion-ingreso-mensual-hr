# Estimación del Ingreso Mensual de Empleados (IBM HR Analytics)

Proyecto de analítica predictiva bajo la metodología **CRISP-DM** para estimar el ingreso mensual justo (`MonthlyIncome` en USD) de un empleado a partir de su perfil laboral, educativo y experiencia, evitando la fuga de datos y sesgos salariales.

## Metodología y Flujo del Proyecto
* **Tipo de problema:** Regresión supervisada.
* **Dataset:** IBM HR Analytics (1.470 registros).
* **Variables predictoras:** 9 variables base (7 numéricas y 2 categóricas) transformadas a 12 características mediante One-Hot Encoding.
* **Modelos evaluados:** Regresión Lineal, Árbol de Decisión, KNN, SVR, MLP y ensambles (Voting, Random Forest y Gradient Boosting).
* **Modelo seleccionado:** `GradientBoostingRegressor` optimizado mediante `GridSearchCV` (CV=5) y validado estadísticamente con ANOVA y Tukey.

## Aplicación Web (Streamlit)
La aplicación permite ingresar el perfil de un empleado nuevo y obtener en tiempo real la estimación de su salario mensual en dólares.

### Estructura del repositorio
* `app.py`: Interfaz web interactiva desarrollada en Streamlit.
* `modelo_salarios.pkl`: Modelo de regresión entrenado y optimizado.
* `columnas_modelo.pkl`: Estructura de columnas esperada por el modelo.
* `requirements.txt`: Dependencias necesarias para el despliegue.

## Autora
* **Paula Valentina Peña Ramirez**
