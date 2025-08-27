
START TRANSACTION;
ALTER TABLE payments ADD COLUMN created_ts_big BIGINT NULL;
UPDATE payments SET created_ts_big = created_ts WHERE created_ts IS NOT NULL;
ALTER TABLE payments
  MODIFY created_ts_big BIGINT NOT NULL,
  DROP COLUMN created_ts,
  CHANGE created_ts_big created_ts BIGINT NOT NULL COMMENT 'epoch seconds (64-bit)';
COMMIT;
