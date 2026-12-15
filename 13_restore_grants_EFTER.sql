GRANT SELECT (gym_id, gym_name)
ON GymDB.Gyms
To 'gym_view_owner'@'localhost';

GRANT SELECT (branch_id, gym_id, address)
ON GymDB.GymBranches
To 'gym_view_owner'@'localhost';

GRANT SELECT (user_id, branch_id)
ON GymDB.Users
To 'gym_view_owner'@'localhost';

GRANT SELECT (member_id, user_id)
ON GymDB.Members
To 'gym_view_owner'@'localhost';