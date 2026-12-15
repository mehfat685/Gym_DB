from config import connect
from passwords import hash_password

# show all gym branches

def show_gyms(cur):
    cur.execute("""
        SELECT g.gym_id, g.gym_name,
         gb.branch_id, gb.address
         FROM Gyms AS g
         LEFT JOIN GymBranches AS gb
             ON g.gym_id = gb.gym_id
         ORDER BY g.gym_id
    """)

    rows = cur.fetchall()

    for row in rows:
        print(row)


# create a gym
def create_gym(cur):

    gym_name = input("Gym name: ").strip()
    cur.execute("""
        INSERT INTO Gyms (gym_name)
        VALUES (%s)
    """, (gym_name,))

    print("Gym created successfully!")

#create a branch
def create_branch(cur):
    show_gyms(cur)

    gym_id = int(input("Gym id: "))
    address = input("Branch address: ").strip()
    cur.execute("""
        INSERT INTO GymBranches (gym_id, address)
        VALUES (%s, %s)
    """, (gym_id, address))

    print("Branch created successfully!")


#Display administrators
def show_admins(cur):
    cur.execute("""
    SELECT u.user_id, u.full_name, u.email, g.gym_name,
    gb.address
    FROM Users AS u
    INNER JOIN GymBranches AS gb
        
        ON u.branch_id = gb.branch_id
    INNER JOIN Gyms AS g
        ON gb.gym_id = g.gym_id
    WHERE u.role = 'admin'
    ORDER BY u.user_id
""")

    admins = cur.fetchall()
    for admin in admins:
        print(admin)
#create an administrator
def create_admin(cur):
    show_gyms(cur)

    full_name = input("Full name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone number: ").strip()
    password = input("Password: ")
    branch_id = int(input("Branch id: "))

    password_hash = hash_password(password)

    cur.execute("""
        INSERT INTO Users (
         full_name, email, password_hash, phone, role, branch_id)
         VALUES (%s, %s, %s, %s,'admin', %s)
    """, (full_name, email, password_hash, phone, branch_id))

    print("Admin created successfully!")

#delete an administrator
def delete_admin(cur):
    show_admins(cur)

    user_id = int(input("Administrator id: "))
    confirmation = input("Confirmation deletion (yes/no): ").strip()

    if confirmation != "yes":
        print("Deletion cancelled!")
        return
    cur.execute("""
        DELETE FROM Users WHERE user_id = %s
        AND role = 'admin'
    """, (user_id,))

    if cur.rowcount == 0:
        print("Administrator not found.")
    else:
        print("Administrator deleted successfully!")

#display statistic
def show_statistics(cur):
    cur.execute("""
        SELECT * FROM v_BranchStatistics
   """)

    rows = cur.fetchall()
    for row in rows:
        print(row)


#creation of actual super admin menu
def superadmin_menu(current_user):
    if current_user['role'] != 'superadmin':
        print("Access denied!")
        return
    while True:
        print("\n==== SuperAdmin Menu ====")
        print("1. Display gyms and branches")
        print("2. Create a gym")
        print("3. Create a branch")
        print("4. Display administrators")
        print("5. Create an administrator")
        print("6. Delete an administrator")
        print("7. Display statistics")
        print("0. Logout")

        choice = input("Choose an option: ")

        if choice == "0":
            print("Logout")
            break

        cnx = connect()

        try:
            with cnx.cursor(dictionary=True) as cur:
                if choice == "1":
                    show_gyms(cur)
                elif choice == "2":
                    create_gym(cur)
                elif choice == "3":
                    create_branch(cur)
                elif choice == "4":
                    show_admins(cur)
                elif choice == "5":
                    create_admin(cur)
                elif choice == "6":
                    delete_admin(cur)
                elif choice == "7":
                    show_statistics(cur)
                else:
                    print("Invalid choice!")

                cnx.commit()
        except Exception as error:
            cnx.rollback()
            print("Operation failed: ", error)

        finally:
            cnx.close()

