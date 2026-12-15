from config import connect


#display own profile
def show_profile(cur,current_user):
    cur.execute("""
        SELECT member_id, full_name, email, phone,
               gym_name, address, joined_on
        FROM v_MemberOverview
        WHERE member_id = %s
    """, (current_user["member_id"],))

    member = cur.fetchone()
    if member is None:
        print("Member not found.")
    else:
        print(member)



#display upcoming training sessions
def show_sessions(cur,current_user):
    cur.execute("""
        SELECT session_id, class_name, 
                starts_at, ends_at, capacity,
                total_bookings, available_places
        FROM v_SessionAvailability
        WHERE branch_id = %s
        AND starts_at > NOW()
        ORDER BY starts_at 
    """, (current_user["branch_id"],))

    rows = cur.fetchall()
    for row in rows:
        print(row)


#display own bookings
def show_bookings(cur,current_user):
    cur.execute("""
        SELECT session_id, class_name,
               starts_at, ends_at,
               booking_status, booked_at
        FROM v_BookingDetails
        WHERE member_id = %s
        ORDER BY starts_at DESC
    """, (current_user["member_id"],))
    rows = cur.fetchall()
    for row in rows:
        print(row)

#eDITING PERSONAL INFO
def edit_profile(cur,current_user):
    show_profile(cur,current_user)
    email = input("New eamil: ").strip()
    phone = input("New phone: ").strip()

    if not email or not phone:
        print("Fields cannot be empty.")
        return
    cur.execute("""
        UPDATE Users
        SET email = %s, phone = %s
        WHERE user_id = %s
        AND role = 'member'
    """,(email,phone,current_user["user_id"]))
    print("Profile updated.")


#book a training session
def book_session(cur,current_user):
    session_id = int(input("Session id: "))
    member_id = current_user["member_id"]
    cur.execute("""
        SELECT session_id, capacity
        FROM TrainingSessions
        WHERE Session_id = %s
        AND branch_id = %s
        AND starts_at > NOW()
        FOR UPDATE
    """,(session_id, current_user["branch_id"]))
    session = cur.fetchone()
    if session is None:
        print("Invalid session or access denied.")
        return
    cur.execute("""
        SELECT booking_status
        FROM Bookings
        WHERE member_id = %s
        AND session_id = %s
    """,(member_id,session_id,))

    booking = cur.fetchone()
    if booking is not None:
        if booking["booking_status"] == "booked":
            print("You have already booked this Session.")
            return
    cur.execute("""
        SELECT COUNT(*) AS total_bookings
        FROM Bookings
        WHERE session_id = %s
        AND booking_status = 'booked'
    """,(session_id,))
    result = cur.fetchone()
    if result["total_bookings"] >= session["capacity"]:
        print("This session is fully booked")
        return
    if booking is None:
        cur.execute("""
            INSERT INTO Bookings(
                member_id, session_id, booking_status)
            VALUES(%s, %s, 'booked')
        """, (member_id,session_id,))
    else:
        cur.execute("""
            UPDATE Bookings
            SET booking_status = 'booked',
                 booked_at = NOW()
            WHERE member_id = %s
            AND session_id = %s
        """,(member_id,session_id,))
    print("Session booked successfully.")


#cancel a booking
def cancel_booking(cur,current_user):
    session_id = int(input("Session id: "))
    cur.execute("""
        SELECT session_id
        FROM TrainingSessions
        WHERE Session_id = %s
        AND branch_id = %s
        AND starts_at > NOW()
        FOR UPDATE
    """,(session_id,current_user["branch_id"]))
    session = cur.fetchone()
    if session is None:
        print("Invalid session or access denied.")
        return
    cur.execute("""
        UPDATE Bookings
        SET booking_status = 'cancelled'
        WHERE member_id = %s
        AND session_id = %s
        AND booking_status = 'booked'
    """, (current_user["member_id"],session_id,))

    if cur.rowcount == 0:
        print("Active booking not found")
    else:
        print("Active booking cancelled")


#Memeber menu
def member_menu(current_user):
    if current_user["role"] != "member":
        print("Access denied.")
        return
    if current_user["member_id"] is None:
        print("Membership not found.")
        return
    while True:
        print("\n==== MEMBER MENU ====")
        print("1. View profile")
        print("2. Edit profile")
        print("3. View Training sessions")
        print("4. Book a training session")
        print("5. Cancel a training session")
        print("6. View my bookings")
        print("0. Logout")

        choice = input("choose an option: ")

        if choice == "0":
            print("Logout!")
            break
        cnx = connect()
        try:
            with cnx.cursor(dictionary=True) as cur:
                if choice == "1":
                    show_profile(cur,current_user)
                elif choice == "2":
                    edit_profile(cur,current_user)
                elif choice == "3":
                    show_sessions(cur,current_user)
                elif choice == "4":
                    book_session(cur,current_user)
                elif choice == "5":
                    cancel_booking(cur,current_user)
                elif choice == "6":
                    show_bookings(cur,current_user)
                else:
                    print("Invalid choice.")
                cnx.commit()
        except Exception as e:
            cnx.rollback()
            print("Operation failed: ",e)
        finally:
            cnx.close()
