import getpass

from auth import hash_pass
from database import initialize_database
from repository import create_user, get_user_by_username

initialize_database()

username = input("Admin username: ").strip()

if username == "":
    print("Username cannot be empty.")
elif get_user_by_username(username) is not None:
    print("That username is already taken.")
else:
    password = getpass.getpass("Admin password: ")
    confirm = getpass.getpass("Confirm password: ")

    if len(password) < 6:
        print("Password must be at least 6 characters.")
    elif password != confirm:
        print("Passwords do not match.")
    else:
        create_user(username, hash_pass(password), "admin")
        print("Admin '" + username + "' created.")