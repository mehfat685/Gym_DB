USE GymDB;

-- CREATE APPLICATION DATABASE ACCOUNT
CREATE USER IF NOT EXISTS 'gym_app'@'%'
IDENTIFIED BY 'LocalGymApp2026!';

-- GYM PERMISSIONS
GRANT SELECT, INSERT
ON GymDB.Gyms
TO 'gym_app'@'%';

-- BRANCH PERMISSION
GRANT SELECT, INSERT
ON GymDB.GymBranches
TO 'gym_app'@'%';

-- user permissions
GRANT SELECT, INSERT, UPDATE, DELETE
ON GymDB.Users
TO 'gym_app'@'%';

-- membership permissions
GRANT SELECT, INSERT
ON GymDB.Members
TO 'gym_app'@'%';

-- training class permissions
GRANT SELECT, INSERT, UPDATE, DELETE
ON GymDB.TrainingClasses
TO 'gym_app'@'%';

-- training sessions permissions
GRANT SELECT, INSERT, UPDATE, DELETE
ON GymDB.TrainingSessions
TO 'gym_app'@'%';

-- booking permissions
GRANT SELECT, INSERT, UPDATE
ON GymDB.Bookings
TO 'gym_app'@'%';

-- give access to views
GRANT SELECT
ON GymDB.v_MemberOverview
TO 'gym_app'@'%';

GRANT SELECT
ON GymDB.v_SessionAvailability
TO 'gym_app'@'%';

GRANT SELECT
ON GymDB.v_BookingDetails
TO 'gym_app'@'%';

GRANT SELECT
ON GymDB.v_BranchStatistics
TO 'gym_app'@'%';

-- CREATE RESTRICTED VIEW REPORTS
CREATE USER IF NOT EXISTS 'gym_view_owner'@'localhost'
IDENTIFIED BY 'LocalGymOwner2026!'
ACCOUNT LOCK;

GRANT SELECT(gym_id, gym_name)
ON GymDB.Gyms
TO 'gym_view_owner'@'localhost';

GRANT SELECT(branch_id, gym_id, address)
ON GymDB.GymBranches
TO 'gym_view_owner'@'localhost';

GRANT SELECT(user_id, branch_id)
ON GymDB.Users
TO 'gym_view_owner'@'localhost';

GRANT SELECT(member_id, user_id)
ON GymDB.Members
TO 'gym_view_owner'@'localhost';


-- secure report view creation

CREATE OR REPLACE
DEFINER = 'gym_view_owner'@'localhost'
SQL SECURITY DEFINER
VIEW v_BranchStatistics_Report AS
SELECT
   g.gym_id, g.gym_name, gb.branch_id, gb.address,
   COUNT(m.member_id) AS total_members
FROM GymBranches AS gb

INNER JOIN Gyms AS g
    ON gb.gym_id = g.gym_id
LEFT JOIN Users AS u
    ON gb.branch_id = u.branch_id
LEFT JOIN Members As m
    ON u.user_id = m.user_id
GROUP BY g.gym_id, g.gym_name, gb.branch_id,
gb.address;

-- report reader creation
CREATE USER IF NOT EXISTS 'gym_report_reader'@'%'
IDENTIFIED BY 'LocalGymReport2026!';

GRANT SELECT
ON GymDB.v_BranchStatistics_Report
TO 'gym_report_reader'@'%';

SHOW GRANTS FOR 'gym_app'@'%';
SHOW GRANTS FOR 'gym_view_owner'@'localhost';
SHOW GRANTS FOR 'gym_report_reader'@'%';
