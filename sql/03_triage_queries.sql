-- 1. Failed or slow transactions grouped by status and error_code
SELECT
  status,
  COALESCE(error_code, 'NONE') AS error_code,
  COUNT(*) AS tx_count,
  MAX(latency_ms) AS max_latency_ms
FROM transactions
GROUP BY status, COALESCE(error_code, 'NONE')
ORDER BY tx_count DESC;

-- 2. Batches joined with known_errors (LEFT JOIN keeps batches without a known error)
SELECT
  b.batch_id,
  b.job_name,
  b.status,
  b.started_at,
  b.sla_minutes,
  COALESCE(k.title, 'No matching known error') AS known_error_title,
  COALESCE(k.runbook_ref, 'Investigate logs & DB') AS runbook_ref
FROM batches b
LEFT JOIN known_errors k
  ON b.error_code = k.error_code;

-- 3. Recent deployments to check if a release happened right before errors
SELECT
  deploy_id,
  service_name,
  version,
  deployed_at,
  status
FROM deployments
ORDER BY deployed_at DESC;
