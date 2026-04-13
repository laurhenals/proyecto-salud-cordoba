# Modelo Predictivo de Demanda de Servicios de Salud
## Departamento de Córdoba, Colombia | 2017-2021 | Proyecciones 2025-2026

---

## Descripción del proyecto

Este proyecto desarrolla un modelo predictivo para estimar la demanda de servicios de salud en el departamento de Córdoba, utilizando datos históricos de RIPS (2017-2021) y capacidad instalada REPS (2026).

El modelo permite:
- Analizar la evolución histórica de la demanda
- Identificar municipios con crecimiento acelerado
- Predecir la demanda para 2025 y 2026
- Visualizar los resultados en un dashboard interactivo

---

## Requisitos

- Python 3.8 o superior
- Conexión a Internet para instalar dependencias

---

## Instalación

1. Abrir una terminal en la carpeta del proyecto

2. Instalar las dependencias:
   pip install -r requirements.txt

---

## Ejecutar el dashboard

En la terminal, ejecutar:
   python -m streamlit run scripts/dashboard_demanda_salud.py

El dashboard se abrirá automáticamente en el navegador.

---

## Archivos incluidos

- data/processed/demanda_agregada.csv - Demanda histórica 2017-2021
- data/processed/capacidad_reps_agregada.csv - Capacidad instalada REPS 2026
- data/processed/predicciones_2025_2026.csv - Predicciones 2025-2026
- scripts/dashboard_demanda_salud.py - Dashboard interactivo
- requirements.txt - Dependencias de Python

---

## Funcionalidades del dashboard

- KPIs principales (demanda total, municipios, periodo)
- Evolución de la demanda 2017-2021 (gráfico de líneas)
- Top 10 municipios por demanda (gráfico de barras)
- Demanda por tipo de servicio (consultas, hospitalizaciones, urgencias, procedimientos)
- Top 10 municipios por capacidad instalada
- Mapa de calor de demanda por municipio y año
- Predicciones 2025-2026 con tabla y gráfico
- Alertas tempranas para municipios con crecimiento acelerado
- Filtro interactivo para seleccionar cualquier municipio

---

## Predicciones incluidas

Municipios con predicciones (mayor demanda del departamento):
- MONTERIA
- CERETE
- SAHAGUN
- LORICA
- TIERRALTA
- CHINU

Servicios con predicciones para cada municipio:
- Consultas
- Procedimientos de salud
- Hospitalizaciones
- Urgencias

---

## Fuente de datos

- RIPS (Registro Individual de Prestación de Servicios) 2017-2021
- REPS (Registro Especial de Prestadores de Servicios de Salud) 2026
- Ministerio de Salud y Protección Social

---

## Tecnologías utilizadas

- Python
- Streamlit (dashboard)
- Plotly (gráficos)
- Pandas (procesamiento de datos)

---

## Autores

- Laura Andrea Ramírez Gómez
- Laura Rhenals Parra
- Carlos Luis Rivera Vivas

Especialización en Analítica de Datos
Corporación Unificada Nacional de Educación Superior (CUN)
Bogotá, 2026

## Repositorio

Este proyecto está disponible en GitHub:  
[https://github.com/laurhenals/proyecto-salud-cordoba](https://github.com/laurhenals/proyecto-salud-cordoba)