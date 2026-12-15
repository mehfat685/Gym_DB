from config import connect
from passwords import verify_password

def login(email,password):
    cnx = connect()

    try:
        with cnx.cursor(dictionary=True) as cur:
            cur.execute("""
                SELECT u.user_id, u.full_name, u.email,
                u.password_hash, u.role, u.branch_id, 
                gb.gym_id, m.member_id
                FROM Users AS u
                LEFT JOIN GymBranches AS gb 
                    ON u.branch_id = gb.branch_id
                LEFT JOIN Members AS m 
                    ON u.user_id = m.user_id
                WHERE u.email = %s
                 """, (email,))


            user = cur.fetchone()

            if user is None:
                return None
            if not verify_password(
                    password,user['password_hash']
            ):
                return None
            del user['password_hash']

            return user
    finally:
        cnx.close()