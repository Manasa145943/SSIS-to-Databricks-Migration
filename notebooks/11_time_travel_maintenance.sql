-- Day 11: Delta time travel and maintenance
-- Example claims version 0 good: claim 1 amount 100, claim 2 amount 50, claim 3 amount 200.
-- Bad update version 1: claim 1 amount becomes 0. Other rows same.
-- Use case: recover after bad update, audit old data, compare before and after.

-- 1. See all versions, time, operation.
DESCRIBE HISTORY claims;

-- 2. Read old good version only. Current table does not change.
SELECT * FROM claims VERSION AS OF 0;

-- 3. Restore whole table to version 0. Creates new version 2, history remains.
-- Danger: later good rows added after version 0 are removed by whole restore.
RESTORE TABLE claims TO VERSION AS OF 0;

-- 4. Vacuum deletes old unused files, not current rows. 168 hours = 7 days recovery window.
-- RETAIN 0 is dangerous because old version recovery may become impossible.
VACUUM claims RETAIN 168 HOURS;

-- 5. Safer use case: later good claim 4 exists, fix only bad claim 1 from version 0.
-- Target is current claims. Source is old good version 0. ON finds same claim_id.
-- WHEN MATCHED updates amount. No insert, so claim 4 stays untouched.
MERGE INTO claims AS target
USING (SELECT * FROM claims VERSION AS OF 0) AS source
ON target.claim_id = source.claim_id
WHEN MATCHED AND target.claim_id = 1
THEN UPDATE SET claim_amount = source.claim_amount;
