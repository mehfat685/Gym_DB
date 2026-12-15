

from auth import login
from superadmin import superadmin_menu
from admin import admin_menu
from staff import staff_menu
from member import  member_menu


print("============================")
print("       GYM MANAGEMENT       ")
print("============================")

email= input("Email: ").strip()
password= input("Password: ")

current_user= login(email, password)

if current_user is None:
    print("Invalid Username or Password.")
else:
    print("Logged In Successfully.")
    print("Welcome, ",current_user["full_name"] )
    print("Role: ",current_user["role"] )

    if( current_user["role"] == "superadmin" ):
        superadmin_menu(current_user)
    elif( current_user["role"] == "admin" ):
        admin_menu(current_user)
    elif( current_user["role"] == "staff" ):
        staff_menu(current_user)
    elif( current_user["role"] == "member" ):
        member_menu(current_user)
    else:
        print("Access Denied.")
