-- 1. Facturación total y cantidad de pedidos por canal de venta (App Móvil, Web, Marketplace)
SELECT 
    canal_venta,
    COUNT(id_pedido) AS total_pedidos,
    SUM(cantidad) AS unidades_vendidas,
    SUM(facturacion_total) AS ingresos_totales
FROM pedidos
GROUP BY canal_venta
ORDER BY ingresos_totales DESC;

-- 2. Top productos más rentables (ordenados por facturación)
SELECT 
    producto,
    categoria,
    SUM(cantidad) AS unidades_vendidas,
    SUM(facturacion_total) AS facturacion
FROM pedidos
GROUP BY producto, categoria
ORDER BY facturacion DESC;

-- 3. Análisis de logística: Estado de los envíos (Entregado, En Camino, Demorado)
SELECT 
    estado_envio,
    COUNT(id_pedido) AS cantidad_pedidos,
    ROUND(COUNT(id_pedido) * 100.0 / (SELECT COUNT(*) FROM pedidos), 2) AS porcentaje_del_total
FROM pedidos
GROUP BY estado_envio
ORDER BY cantidad_pedidos DESC;

-- 4. Evolución de ingresos mensuales (Octubre vs Noviembre)
SELECT 
    mes,
    COUNT(id_pedido) AS pedidos_mes,
    SUM(facturacion_total) AS ingresos_mes,
    ROUND(AVG(facturacion_total), 2) AS ticket_promedio
FROM pedidos
GROUP BY mes
ORDER BY mes ASC;
