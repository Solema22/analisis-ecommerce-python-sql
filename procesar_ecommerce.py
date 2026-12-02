import pandas as pd
import sqlite3

# 1. EXTRACCIÓN: Leer el CSV crudo y auditar volumen inicial
print("📥 Leyendo datos crudos de E-commerce...")
df = pd.read_csv("ventas_ecommerce_crudas.csv")
registros_iniciales = len(df)

# 2. TRANSFORMACIÓN: Limpieza, validaciones y estandarización
# Eliminar pedidos con precios o cantidades faltantes
df = df.dropna(subset=["precio_unitario", "cantidad"])

# Convertir tipos numéricos y filtrar cantidades o precios negativos/cero (conservando decimales por si hay venta por peso)
df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")
df["precio_unitario"] = pd.to_numeric(df["precio_unitario"], errors="coerce")
df = df[(df["cantidad"] > 0) & (df["precio_unitario"] > 0)].copy()

# Validar fechas (descarta filas con formato de fecha inválido)
df["fecha_dt"] = pd.to_datetime(df["fecha"], errors="coerce")
df = df.dropna(subset=["fecha_dt"]).copy()
df["mes"] = df["fecha_dt"].dt.to_period("M").astype(str)
df = df.drop(columns=["fecha_dt"])

# Normalización selectiva: limpiar espacios en todos y aplicar .title() solo en categorías/canales/estados (respetando marcas/siglas en producto)
df["producto"] = df["producto"].str.strip()
for col in ["categoria", "canal_venta", "estado_envio"]:
    df[col] = df[col].str.strip().str.title()

# Calcular facturación total por pedido
df["facturacion_total"] = df["cantidad"] * df["precio_unitario"]

# Resumen de auditoría de limpieza
registros_finales = len(df)
registros_descartados = registros_iniciales - registros_finales
print(f"🧹 Auditoría de limpieza: {registros_iniciales} leídos | {registros_finales} válidos | {registros_descartados} descartados.")

# Guardar CSV limpio para conectar directo a Power BI
df.to_csv("ventas_ecommerce_limpias.csv", index=False)
print("✅ Archivo limpio 'ventas_ecommerce_limpias.csv' generado.")

# 3. CARGA Y CONSULTAS SQL (con manejo completo try / except / finally)
conexion = None
try:
    conexion = sqlite3.connect("ecommerce.db")
    df.to_sql("pedidos", conexion, if_exists="replace", index=False)
    print("🗄️ Datos cargados en la base SQL 'ecommerce.db' (tabla: pedidos).")

    print("\n📊 FACTURACIÓN POR CANAL DE VENTA (Consulta SQL):")
    query = """
    SELECT 
        canal_venta,
        COUNT(*) AS total_pedidos,
        SUM(cantidad) AS unidades,
        SUM(facturacion_total) AS ingresos_totales
    FROM pedidos
    GROUP BY canal_venta
    ORDER BY ingresos_totales DESC;
    """
    print(pd.read_sql_query(query, conexion).to_string(index=False))

except sqlite3.Error as e:
    print(f"❌ Error de base de datos SQLite: {e}")
except Exception as e:
    print(f"❌ Error inesperado durante el procesamiento: {e}")
finally:
    if conexion:
        conexion.close()
        print("\n🔒 Conexión a la base de datos SQLite cerrada correctamente.")
