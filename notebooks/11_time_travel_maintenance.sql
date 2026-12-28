-- Day 11 Time travel
-- Version photo each change. DESCRIBE HISTORY list.
-- VERSION AS OF read old only. RESTORE old current, new version.
-- VACUUM RETAIN 168 HOURS = 7 days recovery files.
DESCRIBE HISTORY claims;
SELECT * FROM claims VERSION AS OF 0;
RESTORE TABLE claims TO VERSION AS OF 0;
VACUUM claims RETAIN 168 HOURS;
-- Later good rows: fix bad claim only MERGE source version 0, keep claim 4.
