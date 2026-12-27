-- Day 9 - SCD Type 1 and Type 2
-- Type 1: erase old city, write new, 1 row, history lost.
-- Type 2: close old row effective_end + is_current=false,
--         insert new row effective_start + is_current=true, history saved.
-- Same city: nothing. Missing person: nothing, no delete.
-- Only one is_current=true row per person.

-- Type 1 MERGE
MERGE INTO members_dim AS target
USING new_members AS source
ON target.member_id = source.member_id
WHEN MATCHED THEN UPDATE SET city = source.city
WHEN NOT MATCHED THEN INSERT (member_id, name, city)
VALUES (source.member_id, source.name, source.city);

-- Type 2 step 1: close Asha Chicago
UPDATE members_dim
SET effective_end = DATE '2027-01-09', is_current = false
WHERE member_id = 1 AND is_current = true;

-- Type 2 step 2: insert Asha Austin and Kiran Denver
INSERT INTO members_dim (member_id, name, city, effective_start, effective_end, is_current)
VALUES (1, 'Asha', 'Austin', DATE '2027-01-10', NULL, true),
       (4, 'Kiran', 'Denver', DATE '2027-01-10', NULL, true);
