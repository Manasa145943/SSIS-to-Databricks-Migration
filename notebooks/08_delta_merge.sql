-- Day 8 - Delta MERGE
-- MERGE = update old people + insert new people in one box.
-- target = saved table, source = today list, ON = match id.
-- Matched update, not matched insert, only in target stays.
-- Rerun same MERGE: no duplicates, idempotent.

MERGE INTO members_dim AS target
USING new_members AS source
ON target.member_id = source.member_id
WHEN MATCHED THEN UPDATE SET city = source.city
WHEN NOT MATCHED THEN INSERT (member_id, name, city)
VALUES (source.member_id, source.name, source.city);

UPDATE members_dim SET city = 'Seattle' WHERE member_id = 101;
DELETE FROM members_dim WHERE member_id = 104;
