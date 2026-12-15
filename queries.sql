USE GymDB;

-- Display all gym companies
SELECT * FROM Gyms;


-- Display only users who are members
SELECT u.user_id, u.full_name, u.email, u.role
FROM Users AS u
WHERE u.role = 'member';

-- Find members whose names starts with A
SELECT u.user_id, u.full_name, u.email
FROM Users AS u
WHERE full_name LIKE 'A%'
AND role = 'member';

-- sort members alphabetically
SELECT u.user_id, u.full_name, u.email
FROM Users AS u
WHERE role = 'member'
ORDER BY u.full_name ASC;

-- Display the second page of members with five member per pages
SELECT u.user_id, u.full_name, u.email
FROM Users AS u
WHERE role = 'member'
ORDER BY u.user_id ASC
LIMIT 5 OFFSET 5;

-- Inner join display branches and their companies
SELECT gb.branch_id, g.gym_name, gb.address
FROM GymBranches AS gb
INNER JOIN Gyms AS g
   ON gb.gym_id = g.gym_id;

-- Multiple joins display members with their gyms
SELECT m.member_id, u.full_name, u.email,
  g.gym_name, gb.address, m.joined_on
FROM Members AS m
INNER JOIN Users AS u
   ON m.user_id = u.user_id
INNER JOIN GymBranches AS gb
   ON u.branch_id = gb.branch_id
INNER JOIN Gyms AS g
   ON gb.gym_id = g.gym_id
ORDER BY m.member_id ASC;

-- Display training sessions with location and class name
SELECT ts.session_id, tc.class_name, g.gym_name, gb.address,
ts.starts_at, ts.ends_at, ts.capacity
FROM TrainingSessions AS ts
INNER JOIN TrainingClasses AS tc
   ON ts.class_id = tc.class_id
INNER JOIN GymBranches AS gb
   ON ts.branch_id = gb.branch_id
INNER JOIN Gyms AS g
   ON gb.gym_id = g.gym_id
ORDER BY ts.starts_at;

-- Display member bookings
SELECT m.member_id, u.full_name, tc.class_name, gb.address,
ts.starts_at, b.booking_status, b.booked_at
FROM Bookings AS b
INNER JOIN Members AS m
   ON b.member_id = m.member_id
INNER JOIN Users AS u
   ON m.user_id = u.user_id
INNER JOIN TrainingSessions AS ts
   ON b.session_id = ts.session_id
INNER JOIN TrainingClasses AS tc
   ON ts.class_id = tc.class_id
INNER JOIN GymBranches AS gb
   ON ts.branch_id = gb.branch_id
ORDER BY ts.starts_at;

-- Count users by role
SELECT u.role,
       COUNT(*) AS total_users
FROM Users AS u
GROUP BY u.role;


-- COUNT MEMBERS AT EACH GYM BRANCH
SELECT gb.branch_id, gb.address,
COUNT(m.member_id) AS total_members
FROM GymBranches AS gb
LEFT JOIN Users AS u
    ON gb.branch_id = u.branch_id
LEFT JOIN Members AS m
    ON u.user_id = m.user_id
GROUP BY gb.branch_id, gb.address;

-- Calculate available places for each session
SELECT ts.session_id, tc.class_name, ts.capacity,
COUNT(b.member_id) AS total_bookings,
ts.capacity - COUNT(b.member_id) AS available_places
FROM TrainingSessions AS ts
INNER JOIN TrainingClasses AS tc
    ON ts.class_id = tc.class_id
LEFT JOIN Bookings AS b
    ON ts.session_id = b.session_id
    AND b.booking_status = 'booked'

GROUP BY ts.session_id, tc.class_name, ts.capacity
ORDER BY ts.session_id;

-- DISPLAY FULLY BOOKED TRAINING SESSIONS
SELECT ts.session_id, tc.class_name, ts.capacity,
COUNT(b.member_id) AS total_bookings
FROM TrainingSessions AS ts
INNER JOIN TrainingClasses AS tc
    ON ts.class_id = tc.class_id
LEFT JOIN Bookings AS b
    ON ts.session_id = b.session_id
    AND b.booking_status = 'booked'
GROUP BY ts.session_id, tc.class_name, ts.capacity
HAVING COUNT(b.member_id) >= ts.capacity;
-- Display session capacity statistics
SELECT
    COUNT(*) AS total_sessions,
    SUM(capacity) AS total_capacity,
    AVG(capacity) AS average_capacity,
    MIN(capacity) AS smallest_capacity,
    MAX(capacity) AS largest_capacity
FROM TrainingSessions;


--  CRUD OPERATIONS

START TRANSACTION;

-- CREATE
INSERT INTO TrainingClasses(class_name)
VALUES('Test Training');

-- READ
SELECT * FROM TrainingClasses
WHERE class_name = 'Test Training';

-- UPDATE
UPDATE TrainingClasses SET class_name = 'Updated Test Training'
WHERE class_name = 'Test Training';

-- CHECK UPDATED RECORDS
SELECT * FROM TrainingClasses
WHERE class_name = 'Updated Test Training';

-- DELETE
DELETE FROM TrainingClasses
WHERE class_name = 'Updated Test Training';

ROLLBACK;