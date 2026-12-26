import json
import os
import re
import smtplib
from email_pass import EMAIL_USER, EMAIL_PASS
from email.message import EmailMessage

users = {}
registered = []   
items = []        
requests = []     

ADMIN_USER = "hachiman"
ADMIN_PASS = "1234567890"


DATA_FILE = "data.json"


def save():
    with open(DATA_FILE, "w") as f:
        json.dump({"users": users, "registered": registered,
                   "items": items, "requests": requests}, f, indent=2)


def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            data = json.load(f)
        users.update(data["users"])
        registered.extend(data["registered"])
        items.extend(data["items"])
        requests.extend(data["requests"])
        for i in registered:
            i.extend([""] * (7 - len(i)))     
        for r in items:
            r.extend([""] * (8 - len(r)))     


def ask(prompt, pattern, error):
    
    while True:
        value = input(prompt).strip()
        if re.fullmatch(pattern, value):
            return value
        print(error)


def same_brand(first, second):
    
    return not first or not second or first.lower() == second.lower()


class tandr():

    def owners(self, report):
        
        return [i for i in registered[:report[3]]
                if i[0].lower() == report[0].lower()
                and i[1].lower() == report[1].lower()
                and same_brand(i[4], report[5])]

    def create_account(self):
        username = ask("CREATE USERNAME: ", r"[A-Za-z0-9_]{3,20}",
                       "USE 3-20 LETTERS, NUMBERS OR _").lower()
        email = ask("ENTER YOUR EMAIL: ",
                    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}",
                    "ENTER A VALID EMAIL, LIKE name@gmail.com").lower()
        password = ask("CREATE PASSWORD: ", r".{6,}",
                       "PASSWORD MUST BE AT LEAST 6 CHARACTERS")

        if not username or not email or not password:
            print("ALL FIELDS ARE REQUIRED")
        elif username in users or username == ADMIN_USER:
            print("USERNAME ALREADY TAKEN")
        else:
            users[username] = [password, email]
            save()
            print("ACCOUNT CREATED")

    def login(self):
        username = input("ENTER USERNAME: ").strip().lower()
        password = input("ENTER PASSWORD: ").strip()

        if username in users and users[username][0] == password:
            print("LOGIN SUCCESSFUL")
            return username

        print("WRONG USERNAME OR PASSWORD")
        return None

    def admin_login(self):
        name = input("ENTER ADMIN NAME: ").strip().lower()
        password = input("ENTER ADMIN PASSWORD: ").strip()

        if name == ADMIN_USER and password == ADMIN_PASS:
            print("ADMIN LOGIN SUCCESSFUL")
            return True

        print("WRONG ADMIN NAME OR PASSWORD")
        return False

    def view_users(self):
        if not users:
            print("NO USERS")

        for username, details in users.items():
            print("\nUSERNAME:", username)
            print("EMAIL:", details[1])

            mine = [i for i in registered if i[3] == username]
            if not mine:
                print("NO ITEMS REGISTERED")

            for i in mine:
                print("-", i[1], i[0], "| BRAND:", i[4] or "-",
                      "| ITEM NO:", i[2])

    def search_item(self):
        item = input("ENTER ITEM NAME: ").strip().lower()
        color = input("ENTER COLOR (PRESS ENTER FOR ANY): ").strip().lower()
        found = False

        for i in registered:
            if i[0].lower() == item and color in ("", i[1].lower()):
                found = True
                print("\nREGISTERED:", i[1], i[0])
                print("USERNAME:", i[3], "| EMAIL:", users[i[3]][1])
                print("BRAND:", i[4] or "-", "| ITEM NO:", i[2])

        for r in items:
            if r[0].lower() == item and color in ("", r[1].lower()):
                found = True
                print("\nREPORTED FOUND:", r[1], r[0], "AT", r[2])
                print("CLAIMED BY:", r[4] or "-")

        if not found:
            print("ITEM NOT THERE")

    def search_user(self):
        username = input("ENTER USERNAME: ").strip().lower()

        if username not in users:
            print("USER NOT FOUND")
            return

        print("\nUSERNAME:", username)
        print("EMAIL:", users[username][1])

        mine = [i for i in registered if i[3] == username]
        if not mine:
            print("NO ITEMS REGISTERED")

        for i in mine:
            print("-", i[1], i[0], "| BRAND:", i[4] or "-",
                  "| ITEM NO:", i[2])

    def view_reported(self):
        if not items:
            print("NO REPORTED ITEMS")

        for report in items:
            print("\nITEM:", report[0])
            print("COLOR:", report[1])
            print("FOUND LOCATION:", report[2])
            print("BRAND:", report[5] or "-")
            print("CLAIMED BY:", report[4] or "-")
            print("MARK GIVEN IN CLAIM:", report[6] or "-")

            for i in self.owners(report):
                print("MATCHING USER:", i[3], "| BRAND:", i[4] or "-",
                      "| ITEM NO:", i[2])
                print("REGISTERED SECRET MARK:", i[5] or "-")
                print("OWNER KEYWORDS:", i[6] or "-")

                for r in requests:
                    if (r[3] == i[3] and r[0].lower() == report[0].lower()
                            and r[1].lower() == report[1].lower()):
                        print("REQUESTED - LOST AT:", r[2])

    def register(self, username):
        item = ask("ENTER ITEM NAME: ", r"[A-Za-z][A-Za-z ]*", "USE LETTERS ONLY")
        color = ask("ENTER COLOR: ", r"[A-Za-z][A-Za-z ]*", "USE LETTERS ONLY")
        company = input("ENTER BRAND (OPTIONAL, PRESS ENTER TO SKIP): ").strip()
        mark = input("ENTER SECRET MARK (PRESS ENTER IF NONE): ").strip()
        keywords = ask("ENTER KEYWORDS (LIKE black,broken at right end): ",
                       r".{3,}", "DESCRIBE THE ITEM")
        uid = f"{len(registered) + 1:02d}"   # auto number: 01, 02, 03

        if not item or not color:
            print("ITEM NAME AND COLOR ARE REQUIRED")
        elif any(not r[4] and r[0].lower() == item.lower()
                 and r[1].lower() == color.lower()
                 and same_brand(company, r[5]) for r in items):
            print("THIS ITEM IS ALREADY FOUND. YOU CANNOT REGISTER IT NOW")
        else:
            registered.append([item, color, uid, username, company, mark,
                               keywords])
            save()
            print("ITEM REGISTERED. ITEM NUMBER:", uid)

    def request(self, username):
        item = input("ENTER ITEM NAME: ").strip()
        color = input("ENTER COLOR: ").strip()
        lost_location = input("ENTER LOST LOCATION: ").strip()

        def same(record):
            return (record[0].lower() == item.lower()
                    and record[1].lower() == color.lower())

        if not lost_location:
            print("LOST LOCATION IS REQUIRED")
        elif not any(i[3] == username and same(i) for i in registered):
            print("ITEM NOT REGISTERED TO YOU. YOU CANNOT REQUEST IT")
        else:
            requests.append([item, color, lost_location, username])
            save()
            print("REQUEST SUBMITTED SUCCESSFULLY")

            if any(not r[4] and any(i[3] == username for i in self.owners(r))
                   and same(r) for r in items):
                print("A MATCH IS ALREADY REPORTED. CHOOSE CLAIM MY ITEM")
            else:
                print("YOU WILL GET AN EMAIL WHEN IT IS REPORTED")

    def report(self):
        item = input("ENTER ITEM NAME: ").strip()
        color = input("ENTER COLOR: ").strip()
        found_location = input("ENTER FOUND LOCATION: ").strip()

        brand = input("ENTER BRAND (PRESS ENTER IF NOT KNOWN): ").strip()

        if not item or not color or not found_location:
            print("ALL FIELDS ARE REQUIRED")
            return

        report = [item, color, found_location, len(registered), None,
                  brand, "", ""]
        items.append(report)
        save()
        print("ITEM REPORTED SUCCESSFULLY")

        for username in {i[3] for i in self.owners(report)}:
            self.send_email(users[username][1], item, color)

    def claim(self, username):
        found = False

        for report in items:
            mine = any(i[3] == username for i in self.owners(report))

            if mine and not report[4]:
                found = True
                print("\nFOUND:", report[1], report[0])

                if input("IS THIS YOURS? (Y/N): ").strip().upper() == "Y":
                    report[6] = input("DESCRIBE YOUR SECRET MARK: ").strip()
                    report[4] = username
                    save()
                    print("CLAIM SENT. ADMIN WILL CHECK YOUR SECRET MARK")

        if not found:
            print("YOU HAVE NO ITEMS TO CLAIM")

    def send_email(self, owner_email, item, color):
        msg = EmailMessage()
        msg["Subject"] = "Lost and Found - Item Matched"
        msg["From"] = EMAIL_USER
        msg["To"] = owner_email
        msg.set_content(f"""
Hello!

An item matching your registered item has been found.

Item: {item}
Color: {color}

Please log in to claim it. The admin will check your secret mark.
""")

        try:
            with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
                server.starttls()
                server.login(EMAIL_USER, EMAIL_PASS)
                server.send_message(msg)
            print("EMAIL SENT SUCCESSFULLY")
        except Exception as e:
            print("EMAIL ERROR:", e)


load()
a = tandr()

while True:

    option = input("""
WELCOME:

1. CREATE ACCOUNT
2. USER LOGIN
3. ADMIN LOGIN
4. REPORT A FOUND ITEM
5. EXIT

ENTER YOUR OPTION: """).strip()

    if option == "1":
        a.create_account()

    elif option == "2":
        user = a.login()

        while user:

            choice = input("""
MENU:

1. REGISTER MY ITEM
2. REQUEST LOST ITEM
3. REPORT A FOUND ITEM
4. CLAIM MY ITEM
5. LOGOUT

ENTER YOUR OPTION: """).strip()

            if choice == "1":
                a.register(user)

            elif choice == "2":
                a.request(user)

            elif choice == "3":
                a.report()

            elif choice == "4":
                a.claim(user)

            elif choice == "5":
                print("LOGGED OUT")
                user = None

            else:
                print("INVALID OPTION")

    elif option == "3":
        admin = a.admin_login()

        while admin:

            choice = input("""
ADMIN MENU:

1. VIEW REPORTED ITEMS
2. VIEW USERS AND ITEMS
3. SEARCH ITEM
4. SEARCH USER
5. LOGOUT

ENTER YOUR OPTION: """).strip()

            if choice == "1":
                a.view_reported()

            elif choice == "2":
                a.view_users()

            elif choice == "3":
                a.search_item()

            elif choice == "4":
                a.search_user()

            elif choice == "5":
                print("LOGGED OUT")
                admin = False

            else:
                print("INVALID OPTION")

    elif option == "4":
        a.report()

    elif option == "5":
        print("THANK YOU")
        break

    else:
        print("INVALID OPTION")
