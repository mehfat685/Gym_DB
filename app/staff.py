from config import connect
from passwords import hash_password
from datetime import date
from admin import show_classes

#display members
def show_members(cur, current_user):
    cur.execute("""
        SELECT member_id, user_id, full_name, email, phone
        , joined_on
        FROM v_MemberOverview
        WHERE branch_id = %s
        ORDER BY member_id
    """, (current_user["branch_id"],))

    rows = cur.fetchall()
    for row in rows:
        print(row)

#register a member
def create_member(cur, current_user):
    full_name = input("Full Name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone Number: ").strip()
    password = input("Password: ")
    password_hash = hash_password(password)

    cur.execute("""
        INSERT INTO Users (
            full_name, email, password_hash,
                phone, role, branch_id)
        VALUES (%s, %s, %s, %s,'member', %s)
    """, (full_name, email, password_hash,
          phone, current_user["branch_id"]))
    user_id = cur.lastrowid
    cur.execute("""
        INSERT INTO Members (user_id, joined_on)
        VALUES (%s, %s)
    """, (user_id, date.today()))
    print("Member created successfully!")

#display training sessions
def show_sessions(cur, current_user):
    cur.execute("""
        SELECT session_id, class_name, starts_at, 
        ends_at, capacity, total_bookings, available_places
        FROM v_SessionAvailability
        WHERE branch_id = %s
        ORDER BY starts_at 
    """, (current_user["branch_id"],))
    rows = cur.fetchall()
    for row in rows:
        print(row)

#create training session for only your own gym
def create_session(cur, current_user):
    show_classes(cur)
    class_id = int(input("Class ID: "))
    starts_at = input("Start Time (YYYY-MM-DD HH:MM:SS): ")
    ends_at =  input("End Time (YYYY-MM-DD HH:MM:SS): ")
    capacity = int(input("Capacity: "))

    cur.execute("""
        INSERT INTO TrainingSessions (
               class_id, branch_id,
               starts_at, ends_at, capacity)
        VALUES (%s, %s, %s, %s,%s)
    """, (class_id, current_user["branch_id"],
          starts_at, ends_at, capacity))
    print("Session created successfully!")


#dlete training sessions
def delete_session(cur, current_user):
    show_sessions(cur, current_user)
    session_id = int(input("Session ID: "))
    confirm = input("Confirm deletion (yes/no): ").strip()
    if confirm != "yes":
        print("Session deletion cancelled!")
        return
    cur.execute("""
        DELETE FROM TrainingSessions
        WHERE session_id = %s
        AND branch_id = %s
    """, (session_id, current_user["branch_id"]))

    if cur.rowcount == 0:
        print("Session not found or access denied!")
    else:
        print("Training Session deleted successfully!")

#display bookings
def show_bookings(cur, current_user):
    cur.execute("""
        SELECT member_id, full_name,
                session_id, class_name,
                starts_at, booking_status, booked_at
        FROM v_BookingDetails
        WHERE branch_id = %s
        ORDER BY starts_at 
    """, (current_user["branch_id"],))
    rows = cur.fetchall()
    for row in rows:
        print(row)


#staff menu
def staff_menu(current_user):
    if current_user["role"] != "staff":
        print("Access denied!")
        return
    while True:
        print("\n===== Staff Menu =====")
        print("1. Display members")
        print("2. Register a member")
        print("3. Display Training sessions")
        print("4. Display training classes")
        print("5. Create a training sessions")
        print("6. Delete a training sessions")
        print("7. Display bookings")
        print("0. Logout")

        choice = input("Enter your choice: ")
        if choice == "0":
            print("Logout!")
            break
        cnx = connect()
        try:
            with cnx.cursor(dictionary=True) as cursor:
                if choice == "1":
                    show_members(cursor, current_user)
                elif choice == "2":
                    create_member(cursor, current_user)
                elif choice == "3":
                    show_sessions(cursor, current_user)
                elif choice == "4":
                    show_classes(cursor)
                elif choice == "5":
                    create_session(cursor, current_user)
                elif choice == "6":
                    delete_session(cursor, current_user)
                elif choice == "7":
                    show_bookings(cursor, current_user)
                else:
                    print("Invalid choice!")

                cnx.commit()
        except Exception as e:
            cnx.rollback()
            print("Operation failed!",e)
        finally:
            cnx.close()
