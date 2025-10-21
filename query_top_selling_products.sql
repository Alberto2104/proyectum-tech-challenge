-- ─────────────────────────────────────────────
-- Archivo: top_3_products.sql
-- Propósito: Consultar los 3 productos más vendidos por cantidad
-- Tabla origen: venta_producto
-- Uso: Ejecutar en DB Browser for SQLite o desde script Python
-- ─────────────────────────────────────────────

-- Consulta principal

SELECT producto, cantidad, total
FROM venta_producto
ORDER BY cantidad DESC
LIMIT 3;
