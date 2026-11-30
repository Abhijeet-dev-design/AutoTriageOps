CREATE TABLE IF NOT EXISTS batches (
  batch_id TEXT PRIMARY KEY,
  job_name TEXT NOT NULL,
  status TEXT NOT NULL,
  started_at TEXT NOT NULL,
  sla_minutes INTEGER NOT NULL,
  error_code TEXT
);

CREATE TABLE IF NOT EXISTS transactions (
  tx_id TEXT PRIMARY KEY,
  batch_id TEXT,
  status TEXT NOT NULL,
  latency_ms INTEGER NOT NULL,
  error_code TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS deployments (
  deploy_id TEXT PRIMARY KEY,
  service_name TEXT NOT NULL,
  version TEXT NOT NULL,
  deployed_at TEXT NOT NULL,
  status TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS known_errors (
  error_code TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  runbook_ref TEXT NOT NULL,
  workaround TEXT NOT NULL
);
