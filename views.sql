USE GymDB;

-- DISPLAY COMPLETE MEMBERSHIP INFORMATION
CREATE OR REPLACE SQL SECURITY INVOKER VIEW v_MemberOverview AS SELECT
  m.member_id, u.user_id, u.full_name, u.email, u.phone,
  g.gym_id, g.gym_name, gb.branch_id, gb.address, m.joined_on
  FROM Members AS m
  INNER JOIN Users AS u
      ON m.user_id = u.user_id
  INNER JOIN GymBranches AS gb
      ON u.branch_id = gb.branch_id
  INNER JOIN Gyms AS g
      ON gb.gym_id = g.gym_id;

-- display training sessions and available places
CREATE OR REPLACE  SQL SECURITY INVOKER VIEW v_SessionAvailability AS SELECT
  ts.session_id, tc.class_name, g.gym_id, g.gym_name,
  gb.branch_id, gb.address, ts.starts_at, ts.ends_at,
  ts.capacity,
  COUNT(b.member_id) AS total_bookings,
  ts.capacity - COUNT(b.member_id) AS available_places
FROM TrainingSessions AS ts
INNER JOIN TrainingClasses AS tc
   ON ts.class_id = tc.class_id
INNER JOIN GymBranches AS gb
   ON ts.branch_id = gb.branch_id
INNER JOIN Gyms AS g
   ON gb.gym_id = g.gym_id
LEFT JOIN Bookings AS b
   ON ts.session_id = b.session_id
   AND b.booking_status = 'booked'
GROUP BY ts.session_id, tc.class_name, g.gym_id,
   g.gym_name, gb.branch_id, gb.address, ts.starts_at,
   ts.ends_at, ts.capacity;

-- display detailed booking information
CREATE OR REPLACE  SQL SECURITY INVOKER VIEW v_BookingDetails AS SELECT
   m.member_id, u.user_id, u.full_name,
   ts.session_id, tc.class_name, g.gym_id, g.gym_name,
   gb.branch_id, gb.address, ts.starts_at, ts.ends_at,
   b.booking_status, b.booked_at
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
INNER JOIN Gyms AS g
   ON gb.gym_id = g.gym_id;

-- display branch statistics for each branch
CREATE OR REPLACE SQL SECURITY INVOKER VIEW v_BranchStatistics AS SELECT
   g.gym_id, g.gym_name,
   gb.branch_id, gb.address,
   COUNT(m.member_id) AS total_members
FROM GymBranches AS gb
INNER JOIN Gyms AS g
   ON gb.gym_id = g.gym_id
LEFT JOIN Users AS u
      ON gb.branch_id = u.branch_id
LEFT JOIN Members AS m
      ON u.user_id = m.user_id
GROUP BY  g.gym_id, g.gym_name, gb.branch_id, gb.address;