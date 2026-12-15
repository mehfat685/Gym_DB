from config import connect
from passwords import hash_password
from datetime import date
# display branches belonging to the admin's gym
def show_branches(cur, current_user):
    cur.execute("""
        SELECT branch_id, gym_id, address
        FROM GymBranches
        WHERE gym_id = %s
        ORDER BY branch_id
    """,(current_user["gym_id"],))

    rows = cur.fetchall()

    for row in rows:
        print(row)


# create a branch
def create_branch(cur, current_user):
    address = input("Branch address: ").strip()

    cur.execute("""
                INSERT INTO GymBranches (gym_id, address)
                VALUES (%s, %s)
    """, (current_user["gym_id"], address))

    print("Branch created successfully!")

#display staff
def show_staff(cur, current_user):
    cur.execute("""
        SELECT u.user_id, u.full_name, u.email,
                u.phone, gb.address
        FROM Users AS u
        INNER JOIN GymBranches AS gb
            ON u.branch_id = gb.branch_id
        WHERE u.role = 'staff'
                AND gb.gym_id = %s
        ORDER BY u.user_id
    """,(current_user["gym_id"],))

    rows = cur.fetchall()
    for row in rows:
        print(row)

# create staff, admin can only register their own staff
# and can create for their own gym only
def create_staff(cur, current_user):
    show_branches(cur, current_user)

    branch_id = int(input("Branch id: "))

    cur.execute("""
        SELECT branch_id 
        FROM GymBranches
        WHERE branch_id = %s
        AND gym_id = %s
    """, (branch_id, current_user["gym_id"]))

    branch =cur.fetchone()

    if branch is None:
        print("Invalid branch or access denied!")
        return
    full_name = input("Full name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone number: ").strip()
    password = input("Password: ")
    password_hash = hash_password(password)

    cur.execute("""
        INSERT INTO Users (
        full_name, email, password_hash,
        phone, role, branch_id)
        VALUES (%s, %s, %s, %s,'staff', %s)
    """, (full_name, email, password_hash, phone, branch_id))
    print("Staff created successfully!")

#delete staff
def delete_staff(cur, current_user):
    show_staff(cur, current_user)
    user_id = int(input("Staff id:"))
    confirmation = input("Confirm deletion (yes/no): ").strip()

    if confirmation != "yes":
        print("Staff deletion cancelled!")
        return
    cur.execute("""
        DELETE u 
        FROM Users As u
        INNER JOIN GymBranches AS gb
            ON u.branch_id = gb.branch_id
        WHERE u.user_id = %s
        AND u.role = 'staff'
        AND gb.gym_id = %s
    """, (user_id, current_user["gym_id"]))

    if cur.rowcount == 0:
        print("Staff not found or access denied!")
    else:
        print("Staff deleted successfully!")


# display members
def show_members(cur, current_user):
    cur.execute("""
        SELECT member_id, user_id, full_name, email,
               phone, address,  joined_on
        FROM v_MemberOverview
        WHERE gym_id = %s
        ORDER BY member_id
    """, (current_user["gym_id"],))
    rows = cur.fetchall()
    for row in rows:
        print(row)

#Register members
def create_member(cur, current_user):
    show_branches(cur, current_user)
    branch_id = int(input("Branch id: "))
    cur.execute("""
        SELECT Branch_id 
        FROM GymBranches
        WHERE branch_id = %s
        AND gym_id = %s
    """, (branch_id, current_user["gym_id"]))
    branch =cur.fetchone()
    if branch is None:
        print("Invalid branch or access denied!")
        return
    full_name = input("Full name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone number: ").strip()
    password = input("Password: ")
    password_hash = hash_password(password)

    cur.execute("""
        INSERT INTO Users (
                full_name, email, password_hash,
                phone, role, branch_id)
        VALUES (%s, %s, %s, %s,'member', %s)
        """, (full_name, email, password_hash, phone, branch_id))
    user_id = cur.lastrowid

    cur.execute("""
        INSERT INTO Members (user_id, joined_on)
        VALUES (%s, %s)
    """, (user_id, date.today()))
    print("Member created successfully!")

#delete a member
def delete_member(cur, current_user):
    show_members(cur, current_user)
    user_id = int(input("Member's user id: "))
    confirmation = input("Confirm deletion (yes/no): ").strip()
    if confirmation != "yes":
        print("Member deletion cancelled!")
        return
    cur.execute("""
        DELETE u 
        FROM Users As u
        INNER JOIN GymBranches AS gb
           ON u.branch_id = gb.branch_id
        WHERE u.user_id = %s
        AND u.role = 'member'
        AND gb.gym_id = %s
    """, (user_id, current_user["gym_id"]))

    if cur.rowcount == 0:
        print("Member not found or access denied!")
    else:
        print("Member deleted successfully!")


#display training session
def show_sessions(cur, current_user):
    cur.execute("""
       SELECT session_id,class_name, address,
                starts_at, ends_at, capacity,
                total_bookings, available_places
       FROM v_SessionAvailability
       WHERE gym_id = %s
       ORDER BY starts_at
    """, (current_user["gym_id"],))
    rows = cur.fetchall()
    for row in rows:
        print(row)
#display all available training  classes
def show_classes(cur):
    cur.execute("""
        SELECT class_id, class_name
        FROM TrainingClasses
        ORDER BY class_id
    """)
    rows = cur.fetchall()
    for row in rows:
        print(row)

#CREATE TRAINING sessions
def create_session(cur, current_user):
    show_branches(cur, current_user)
    branch_id = int(input("Branch id: "))
    cur.execute("""
        SELECT branch_id
        FROM GymBranches
        WHERE branch_id = %s
        AND gym_id = %s
    """, (branch_id, current_user["gym_id"]))
    branch =cur.fetchone()
    if branch is None:
        print("Invalid branch or access denied!")
        return

    show_classes(cur)

    class_id = int(input("Class id: "))

    starts_at = input("Start at (YYYY-MM-DD HH:MM:SS): ")
    ends_at = input("End at (YYYY-MM-DD HH:MM:SS): ")
    capacity = int(input("Capacity: "))

    cur.execute("""
        INSERT INTO TrainingSessions (
            class_id, branch_id, 
            starts_at,ends_at, capacity)
        VALUES (%s, %s, %s, %s,%s)
    """, (class_id, branch_id, starts_at, ends_at, capacity))
    print("Session created successfully!")

#delete training sessions
def delete_session(cur, current_user):
    show_sessions(cur, current_user)
    session_id = int(input("Session id: "))
    confirmation = input("Confirm deletion (yes/no): ").strip()
    if confirmation != "yes":
        print("Session deletion cancelled!")
        return
    cur.execute("""
        DELETE ts
        FROM TrainingSessions AS ts
        INNER JOIN GymBranches AS gb
            on ts.branch_id = gb.branch_id
        WHERE ts.session_id = %s
        AND gb.gym_id = %s
    """, (session_id, current_user["gym_id"]))
    if cur.rowcount == 0:
        print("Session not found or access denied!")
    else:
        print("T raining Session deleted successfully!")



#display branch statistics
def show_statistics(cur, current_user):
    cur.execute("""
        SELECT gym_name, branch_id, address, total_members
        FROM v_BranchStatistics
        WHERE gym_id = %s
        ORDER BY branch_id
    """, (current_user["gym_id"],))
    rows = cur.fetchall()
    for row in rows:
        print(row)

#admin menu
def admin_menu(current_user):
    if current_user["role"] != "admin":
        print("You are not an administrator! Access denied!")
        return
    while True:
        print("\n===== Admin Menu =====")
        print("1. Display branches")
        print("2. Create a branches")
        print("3. Display staff")
        print("4. Create a staff")
        print("5. Delete a staff")
        print("6. Display members")
        print("7. Register a member")
        print("8. Delete a member")
        print("9. Display training sessions")
        print("10. Display training classes")
        print("11. Create a training session")
        print("12. Delete a training session")
        print("13. Display statistics")
        print("0. Logout")

        choice = input("Choose an option: ")

        if choice == "0":
            print("Logout!")
            break
        cnx = connect()

        try:
            with cnx.cursor(dictionary=True) as cur:
                if choice == "1":
                    show_branches(cur, current_user)
                elif choice == "2":
                    create_branch(cur, current_user)
                elif choice == "3":
                    show_staff(cur, current_user)
                elif choice == "4":
                    create_staff(cur, current_user)
                elif choice == "5":
                    delete_staff(cur, current_user)
                elif choice == "6":
                    show_members(cur, current_user)
                elif choice == "7":
                    create_member(cur, current_user)
                elif choice == "8":
                    delete_member(cur, current_user)
                elif choice == "9":
                    show_sessions(cur, current_user)
                elif choice == "10":
                    show_classes(cur)
                elif choice == "11":
                    create_session(cur, current_user)
                elif choice == "12":
                    delete_session(cur, current_user)
                elif choice == "13":
                    show_statistics(cur, current_user)
                else:
                    print("Invalid input!")

                cnx.commit()

        except Exception as e:
            cnx.rollback()
            print("Operation failed: ",e)
        finally:
            cnx.close()


