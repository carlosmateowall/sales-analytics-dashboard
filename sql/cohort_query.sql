-- KPIs de Vendas — Dashboard Executivo

-- 1. Receita total por mês e canal
SELECT
    DATE_TRUNC('month', data_venda)  AS mes,
    canal_venda,
    COUNT(DISTINCT pedido_id)        AS total_pedidos,
    COUNT(DISTINCT cliente_id)       AS clientes_unicos,
    ROUND(SUM(valor_total), 2)       AS receita_total,
    ROUND(AVG(valor_total), 2)       AS ticket_medio,
    ROUND(SUM(valor_total) / COUNT(DISTINCT cliente_id), 2) AS receita_por_cliente
FROM vendas
WHERE data_venda >= DATE_TRUNC('year', CURRENT_DATE)
GROUP BY 1, 2
ORDER BY 1 DESC, receita_total DESC;

-- 2. Top 10 produtos por receita
SELECT
    produto_nome,
    categoria,
    SUM(quantidade)          AS unidades_vendidas,
    ROUND(SUM(valor_total), 2) AS receita_total,
    ROUND(AVG(valor_total / quantidade), 2) AS preco_medio_unitario
FROM vendas v
JOIN produtos p ON v.produto_id = p.id
GROUP BY produto_nome, categoria
ORDER BY receita_total DESC
LIMIT 10;

-- 3. Taxa de retenção mensal
WITH clientes_mes AS (
    SELECT
        cliente_id,
        DATE_TRUNC('month', data_venda) AS mes
    FROM vendas
    GROUP BY 1, 2
),
retencao AS (
    SELECT
        curr.mes,
        COUNT(DISTINCT curr.cliente_id) AS clientes_ativos,
        COUNT(DISTINCT prev.cliente_id) AS clientes_retidos
    FROM clientes_mes curr
    LEFT JOIN clientes_mes prev
        ON curr.cliente_id = prev.cliente_id
        AND prev.mes = curr.mes - INTERVAL '1 month'
    GROUP BY curr.mes
)
SELECT
    mes,
    clientes_ativos,
    clientes_retidos,
    ROUND(100.0 * clientes_retidos / clientes_ativos, 1) AS taxa_retencao_pct
FROM retencao
ORDER BY mes DESC;
