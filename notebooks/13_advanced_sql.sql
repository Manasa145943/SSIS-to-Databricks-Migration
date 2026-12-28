-- Day 13: Advanced SQL
-- Claims = bills. Members = people list.
-- Claims: 1,101,100,PAID,2026-12-01; 2,101,50,PAID,2026-12-03; 3,101,200,DENIED,2026-12-05;
-- 4,102,300,PAID,2026-12-02; 5,102,100,paid,2026-12-04; 6,103,NULL,PAID,2026-12-02;
-- 7,103,75,DENIED,2026-12-06; 8,999,500,PENDING,2026-12-06.
-- Members: 101 Asha Gold; 102 Ravi Silver; 103 Meena Gold; 105 Kiran Bronze.

-- 1. CTE WITH: name a small step, then use it. Use case paid total per member.
-- upper(status) includes claim 5 paid. coalesce(amount,0) changes Meena null to 0.
-- Result Asha 150, Ravi 400, Meena 0.
WITH paid AS (
  SELECT * FROM claims WHERE upper(status) = 'PAID'
)
SELECT member_id, sum(coalesce(amount, 0)) AS total_paid
FROM paid
GROUP BY member_id;

-- 2. CASE WHEN: SQL if-else, first true condition wins.
-- Categorize amount_band HIGH >=200, STANDARD >0, else ZERO_OR_NULL.
-- Claim 3 HIGH, claim 1 STANDARD, claim 6 ZERO_OR_NULL.
SELECT *,
  CASE WHEN amount >= 200 THEN 'HIGH'
       WHEN amount > 0 THEN 'STANDARD'
       ELSE 'ZERO_OR_NULL' END AS amount_band
FROM claims;

-- 3. QUALIFY: filter window result same query. Latest bill real members only.
-- Join members removes claim 8 member 999. row_number newest =1.
-- Result claims 3,5,7.
SELECT c.*
FROM claims c
JOIN members m ON c.member_id = m.member_id
QUALIFY row_number() OVER (
  PARTITION BY c.member_id ORDER BY c.claim_date DESC
) = 1;

-- 4. PIVOT: status row values become PAID/DENIED columns.
-- Inner query cleans status with upper. sum(amount) combines Asha 100+50=150 one cell.
-- Result Asha 150/200, Ravi 400/null, Meena null/75, member999 null/null.
SELECT * FROM (
  SELECT member_id, upper(status) AS status_clean, amount FROM claims
)
PIVOT (sum(amount) FOR status_clean IN ('PAID', 'DENIED'));

-- 5. NOT EXISTS: bills with no matching member, same idea left_anti. Result claim 8.
-- SELECT * works inside; SELECT 1 is common because only existence is checked.
SELECT *
FROM claims c
WHERE NOT EXISTS (
  SELECT 1 FROM members m WHERE m.member_id = c.member_id
);

-- 6. UNION removes duplicates. UNION ALL keeps duplicates and is faster.
-- Same claim from two loads: UNION once, UNION ALL twice.
SELECT claim_id FROM claims
UNION ALL
SELECT claim_id FROM claims;
