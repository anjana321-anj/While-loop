# Question-1:
total=0
while True:
  integer=int(input("Enter the positive integer: "))
  if integer==0:
      break
  else:
      total+=integer
print(total)

# Question-2:
n=int(input("Enter the positive integer : "))
while n>=1:
    print(n)
    if n==1:
        print("Lower threshold reached")
    n-=1

# Question-3:
import random
target=random.randint(1,100)
while True:
    guess=int(input("Guess the number(1-100) : "))
    if guess>target:
        print("Too high")
    elif guess<target:
        print("Too low")
    else:
        print("Correct")
        break
    
# Question-4:
while True:
    password=input("Enter the password: ")
    if len(password)<8:
        print("Password must be of 8+ characters!")
    else:
        print("Password accepted")
        break

#Question-5:
total=0
counter=1
while counter<=50:
    total+=counter
    counter+=1
print(total)

# Question-6:
num=int(input("Enter the number : "))
number=1
while number<=10:
     product=num*number
     print(f"{num}x{number}={product}")
     number+=1
     
# Question-7:
import random
target=random.randint(1,50)
chances=7
while chances<=7:
    guess=int(input("Guess the number(1-50) : "))
    chances-=1
    print(f"Now you have {chances} attempts left ")

# Question-8:
player_1=0
player_2=0
while True:
   p1=input("p1 Enter choice(Rock/Paper/scissor) : ")
   p2=input("p2 Enter choice(Rock/Paper/scissor) : ")
   if p1==p2:
       print("It's a tie!")
   elif  p1=="paper" and p2=="rock" or \
         p1=="scissor" and p2=="paper" or \
         p1=="rock" and p2=="paper":
         player_1+=1
         print("player 1 wins the round. ")
   else:
       player_2+=1
       print("player 2 wins.")
    
   print(f"Player_1 : {player_1} - Player_2 : {player_2}")
   if player_1==5:
       print("Player 1 won the game")
       break
   if player_2==5:
       print("player 2 won the game")         
       break
   
# Question-9:
floor=1
while True:
    try:
       destination=int(input("Enter the floor you want to go : "))
       if destination==0:
        print("goodbye")
        break
       if destination>floor:
           print("Going up")
       elif destination<floor:
           print("Going down")
       else:
           print("You are already on the requested floor")
       floor=destination
    except ValueError:
        print("Invalid input. Please enter a number.")

# Question=10:
ratings=['4+','9+','12+','17+','4+','12+','4+','9+','17+','12+','4+','17+']
content_ratings={}
frequency=0
while frequency<len(ratings):
    r=ratings[frequency]
    if r in content_ratings:
        content_ratings[r]+=1
    else:
        content_ratings[r]=1
    frequency+=1
print(content_ratings)

# Question-11:
students = ['Ram', 'Hari']

while True:
    print("\n--- Student Management System ---")
    print("1. Create (Add Student)")
    print("2. Read (View Students)")
    print("3. Update (Edit Student)")
    print("4. Delete (Remove Student)")
    print("5. Exit")
    
    choice = input("Enter choice (1-5): ")

    if choice == '1':
        name = input("Enter student name: ")
        students.append(name)
        print(f"Student '{name}' added successfully.")

    elif choice == '2':
        if not students:
            print("The student list is currently empty.")
        else:
            print("\nList of Students:")
            for index, name in enumerate(students):
                print(f"{index}: {name}")

    elif choice == '3':
        if not students:
            print("Nothing to update. List is empty.")
            continue
        try:
            idx = int(input("Enter the index to update: "))
            if idx < len(students):
                new_name = input("Enter the new name: ")
                students[idx] = new_name
                print("Update complete.")
            else:
                print("Invalid index number.")
        except ValueError:
            print("Please enter a valid numeric index.")

    elif choice == '4':
        if not students:
            print("Nothing to delete. List is empty.")
            continue
        try:
            idx = int(input("Enter the index to delete: "))
            if idx < len(students):
                removed = students.pop(idx)
                print(f"Student '{removed}' removed successfully.")
            else:
                print("Invalid index number.")
        except ValueError:
            print("Please enter a valid numeric index.")

    elif choice == '5':
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice, please try again.")
               
# Question-12:
library = []

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Update Book")
    print("4. Remove Book")
    print("5. Search Book")
    print("6. Exit")
    
    choice = input("Select an option: ")

    if choice == '1':
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        library.append({'title': title, 'author': author})
        print("Book added successfully!")

    elif choice == '2':
        if not library:
            print("Book not found (Library is empty).")
        else:
            for idx, book in enumerate(library):
                print(f"[{idx}] Title: {book['title']}, Author: {book['author']}")

    elif choice == '3':
        try:
            idx = int(input("Enter book index to update: "))
            if 0 <= idx < len(library):
                library[idx]['title'] = input("Enter new title: ")
                library[idx]['author'] = input("Enter new author: ")
                print("Book updated successfully!")
            else:
                print("Invalid index number.")
        except ValueError:
            print("Error: Please enter a numeric index.")

    elif choice == '4':
        try:
            idx = int(input("Enter book index to remove: "))
            if 0 <= idx < len(library):
                library.pop(idx)
                print("Book removed successfully!")
            else:
                print("Invalid index number.")
        except ValueError:
            print("Error: Please enter a numeric index.")

    elif choice == '5':
        search_query = input("Enter book title to search: ").lower()
        found = False
        for book in library:
            if search_query in book['title'].lower():
                print(f"Found - Title: {book['title']}, Author: {book['author']}")
                found = True
        if not found:
            print("Book not found.")

    elif choice == '6':
        break
    
# Question-13:
contact_details = [
    {'name': 'ram', 'phone': '9899999999', 'email': 'ram123@email.com'},
    {'name': 'sita', 'phone': '1122334455', 'email': 'sita324@email.com'}
]

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact\n2. View All\n3. Update\n4. Delete\n5. Search\n6. Exit")
    choice = input("Choice: ")

    if choice == '1':
        name = input("Name: ")
        
        # Phone Validation
        phone = input("Phone (10 digits): ")
        while len(phone) != 10 or not phone.isdigit():
            phone = input("Invalid! Enter 10-digit phone: ")
            
        # Email Validation
        email = input("Email: ")
        while "@" not in email:
            email = input("Invalid! Email must contain '@': ")
            
        contact_details.append({'name': name, 'phone': phone, 'email': email})
        print("Contact saved.")

    elif choice == '2':
        if not contact_details:
            print("Contact book is empty.")
        else:
            for i, c in enumerate(contact_details):
                print(f"{i}. {c['name']} | {c['phone']} | {c['email']}")

    elif choice == '3':
        try:
            idx = int(input("Enter index to update: "))
            if 0 <= idx < len(contact_details):
                contact_details[idx]['name'] = input("New Name: ")
                # (You could add phone/email validation here as well)
                contact_details[idx]['phone'] = input("New Phone: ")
                contact_details[idx]['email'] = input("New Email: ")
                print("Contact updated.")
            else:
                print("Invalid index.")
        except ValueError:
            print("Enter a number.")

    elif choice == '4':
        try:
            idx = int(input("Enter index to delete: "))
            if 0 <= idx < len(contact_details):
                contact_details.pop(idx)
                print("Contact deleted.")
            else:
                print("Invalid index.")
        except ValueError:
            print("Enter a number.")

    elif choice == '5':
        query = input("Search name: ").lower()
        found = [c for c in contact_details if query in c['name'].lower()]
        if found:
            for c in found:
                print(f"Name: {c['name']}, Phone: {c['phone']}, Email: {c['email']}")
        else:
            print("No contacts found.")

    elif choice == '6':
        break
                                