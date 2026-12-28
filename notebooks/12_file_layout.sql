-- Day 12 File layout
-- Small files: many tiny files slow queries. OPTIMIZE packs files, rows unchanged.
OPTIMIZE claims;
-- Partition: separate folders by value, good for large table claim_month, bad member_id millions.
-- CREATE TABLE claims (...) PARTITIONED BY (claim_month);
-- Liquid clustering packs similar member/date rows, file stats skip files.
ALTER TABLE claims CLUSTER BY (member_id, claim_date);
OPTIMIZE claims;
-- ZORDER older way
-- OPTIMIZE claims ZORDER BY (member_id, claim_date);
-- Tiny table needs neither.
