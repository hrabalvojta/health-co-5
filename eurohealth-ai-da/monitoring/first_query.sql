-- EuroHealth AI Helpdesk — First Monitoring Query (AI-DA Role)
-- Day 16 MVP: Average response time in the last hour
--
-- Data source: JSONL log entries parsed into a SQL-queryable table
-- Table: query_logs (mirrors governance/evidence/audit-log-schema.json)

-- Query 1: Average response time in the last hour
SELECT
    DATE_TRUNC('minute', timestamp) AS minute,
    COUNT(*)                        AS query_count,
    ROUND(AVG(latency_ms), 0)      AS avg_latency_ms,
    ROUND(MAX(latency_ms), 0)      AS max_latency_ms,
    ROUND(MIN(latency_ms), 0)      AS min_latency_ms
FROM query_logs
WHERE timestamp >= NOW() - INTERVAL '1 hour'
GROUP BY DATE_TRUNC('minute', timestamp)
ORDER BY minute DESC;

-- Query 2: Policy violation summary (last 24 hours)
SELECT
    policy_rule_id,
    policy_action,
    COUNT(*) AS trigger_count
FROM query_logs
WHERE policy_triggered = TRUE
  AND timestamp >= NOW() - INTERVAL '24 hours'
GROUP BY policy_rule_id, policy_action
ORDER BY trigger_count DESC;

-- Query 3: Language distribution (last 24 hours)
SELECT
    language,
    COUNT(*)                                    AS query_count,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 1) AS percentage
FROM query_logs
WHERE timestamp >= NOW() - INTERVAL '24 hours'
GROUP BY language
ORDER BY query_count DESC;
