
# ===== NOTES APP PRO =====

# Create notes file
file = open("notes.txt", "a")
file.close()


# ===== ADD NOTE =====

def add_note():
    note = input("Enter your note: ")

    with open("notes.txt", "a") as file:
        file.write(note + "\n")

    print("Note added successfully!")


# ===== VIEW NOTES =====

def view_notes():
    with open("notes.txt", "r") as file:
        notes = file.readlines()

    if len(notes) == 0:
        print("No notes found!")

    else:
        print("\n===== YOUR NOTES =====")

        for i in range(len(notes)):
            print(i + 1, ".", notes[i].strip())


# ===== SEARCH NOTE =====

def search_note():
    keyword = input("Enter keyword to search: ")

    with open("notes.txt", "r") as file:
        notes = file.readlines()

    found = False

    for note in notes:
        if keyword.lower() in note.lower():
            print("Found:", note.strip())
            found = True

    if found == False:
        print("No matching note found!")


# ===== MAIN MENU =====

while True:

    print("\n===== NOTES APP =====")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Search Note")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_note()

    elif choice == "2":
        view_notes()

    elif choice == "3":
        search_note()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, 3, or 4.")
