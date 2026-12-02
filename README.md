# 📊 Pipeline ETL y Análisis de E-commerce (Python + SQL + Power BI)

![Python](https://shields.io)
![Pandas](https://shields.io)
![SQLite](https://shields.io)
![Power BI](https://shields.io)

Proyecto de Ingeniería y Análisis de Datos de punta a punta que automatiza la limpieza de datos comerciales y logísticos crudos, los almacena en una base de datos relacional SQL y genera un tablero ejecutivo interactivo en Power BI.

## 📸 Vista Previa del Tablero (Power BI)
![Dashboard de E-commerce](./docs/dashboard.png)

## 🔄 Flujo del Pipeline (ETL + BI)
1. **Extracción (`ventas_ecommerce_crudas.csv`):** Ingesta de registros de pedidos con inconsistencias típicas (espacios en blanco, formatos de texto desordenados y valores nulos).
2. **Transformación y Limpieza (`procesar_ecommerce.py`):** Script en Python con **Pandas** que depura registros incompletos, estandariza categorías y canales de venta, y calcula métricas derivadas (`facturacion_total` y `mes`).
3. **Carga y Consultas SQL (`ecommerce.db` + `consultas_negocio.sql`):** Persistencia en base de datos relacional **SQLite** y consultas analíticas (`GROUP BY`, agregaciones y porcentajes logísticos) sobre ingresos por canal, ranking de productos y estado de envíos.
4. **Visualización Ejecutiva (`dashboard_ecommerce.pbix`):** Tablero interactivo en **Power BI** para el seguimiento de KPIs comerciales y de logística.

## 📂 Estructura del Proyecto
```text
analisis-ecommerce-python-sql/
├── docs/
│   └── dashboard.png              # Captura del tablero en Power BI
├── consultas_negocio.sql          # Consultas SQL analíticas
├── dashboard_ecommerce.pbix       # Archivo editable de Power BI
├── ecommerce.db                   # Base de datos SQLite generada
├── procesar_ecommerce.py          # Script ETL en Python (Pandas + SQLite)
├── requirements.txt               # Dependencias del proyecto en Python
├── ventas_ecommerce_crudas.csv    # Dataset original con errores
├── ventas_ecommerce_limpias.csv   # Dataset depurado listo para BI
└── README.md                      # Documentación del proyecto
```

## ⚙️ Ejecución Local
1. Clonar el repositorio:
   ```bash
   git clone https://github.com
   cd analisis-ecommerce-python-sql
   ```
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecutar el proceso ETL:
   ```bash
   python procesar_ecommerce.py
   ```
