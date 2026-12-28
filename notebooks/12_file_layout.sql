-- Day 12: File layout
-- Example claims columns: claim_id, member_id, claim_date, claim_month, amount, status.
-- Example rows: 1,101,2026-12-01,2026-12,100,PAID; 2,101,2026-12-03,2026-12,50,PAID;
-- 3,102,2026-12-02,2026-12,200,DENIED; 4,102,2027-01-04,2027-01,300,PAID.

-- 1. Small files problem: many tiny loads create 1000 tiny files.
-- Query opens 1000 files and becomes slow. OPTIMIZE packs small files into fewer bigger files.
-- Rows and amounts do not change.
OPTIMIZE claims;

-- 2. Partition example: December rows in 2026-12 folder, January rows in 2027-01 folder.
-- December query reads December folder and skips January folder.
-- Good use case: large table, queries filter claim_month, each month has many rows.
-- Bad use case: partition by member_id with millions of members creates millions of tiny folders.
-- CREATE TABLE claims (...) PARTITIONED BY (claim_month);

-- 3. Liquid clustering example: member 101 December bills packed near each other.
-- File statistics store min/max member and date. Query member 101 December skips files
-- containing only members 500 to 600 because member 101 cannot be inside those files.
-- ALTER sets clustering rule. OPTIMIZE rewrites and packs existing files using rule.
ALTER TABLE claims CLUSTER BY (member_id, claim_date);
OPTIMIZE claims;

-- Query example helped by clustering:
SELECT * FROM claims
WHERE member_id = 101
  AND claim_date >= DATE '2026-12-01'
  AND claim_date < DATE '2027-01-01';

-- 4. ZORDER is older packing method. Liquid clustering is newer and flexible.
-- OPTIMIZE claims ZORDER BY (member_id, claim_date);

-- 5. Tiny table use case: only 100 rows needs no partition or clustering.
-- One small file is already fast, extra organization adds work without benefit.
