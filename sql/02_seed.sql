DELETE FROM batches;
DELETE FROM transactions;
DELETE FROM deployments;
DELETE FROM known_errors;

INSERT INTO known_errors VALUES
  ('DB_POOL_EXHAUSTED', 'Database connection pool exhausted', 'runbooks/db_pool_exhausted.md', 'Check active DB sessions, verify recent deploys, and confirm rollback config before pool tuning.');

INSERT INTO deployments VALUES
  ('DEP-901', 'tx-service', 'v2.4.1', '2026-11-30T07:45:00Z', 'SUCCEEDED'),
  ('DEP-902', 'batch-job', 'v1.9.0', '2026-11-30T07:50:00Z', 'SUCCEEDED');

INSERT INTO batches VALUES
  ('B-501', 'EOD_SETTLEMENT', 'FAILED', '2026-11-30T08:00:05Z', 30, 'DB_POOL_EXHAUSTED'),
  ('B-502', 'DAILY_RECON', 'RUNNING', '2026-11-30T07:10:00Z', 45, NULL);

INSERT INTO transactions VALUES
  ('TX-1001', 'B-501', 'SUCCESS', 42, NULL, '2026-11-30T08:00:01Z'),
  ('TX-1002', 'B-501', 'RETRY', 2450, 'UPSTREAM_SLOW', '2026-11-30T08:01:12Z'),
  ('TX-1003', 'B-501', 'FAILED', 5005, 'DB_POOL_EXHAUSTED', '2026-11-30T08:02:04Z'),
  ('TX-1004', NULL, 'SUCCESS', 38, NULL, '2026-11-30T08:02:10Z'),
  ('TX-1005', 'B-501', 'FAILED', 5012, 'DB_POOL_EXHAUSTED', '2026-11-30T08:02:15Z');
