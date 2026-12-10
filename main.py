print(f"My NootBook")
print(f"------------")
allNotes = []

while True:
    """Create Note"""
    menu = print(f"""
    ----------------
    1. Create Note
    2. All Notes
    3. Delete Note
    4. Update Note
    ----------------""")
    selection = input("Your Answer: ")

    if selection == "1":
        while True:
            text = input("Enter A Note (press < to main menu): ")
            if text.strip() == "<":
                break
            allNotes.append(text)
            print("Note Saved")

    elif selection == "2":
        print("See All Notes\n-------------------")
        if not allNotes:
            print("No notes yet.")
        else:
            for index, item in enumerate(allNotes, start=1):
                print(f"{index}. {item}")

    elif selection == "3":
        """
        first check wheather the input < or other digit
        then if  wrong input it want to take input again
        if

        """
        while True:
            if not allNotes:
                print("No Notes to delete")
                break
            for index, item in enumerate(allNotes, start=1):
                print(f"{index}. {item}")
            raw = input("Which Note You Want to delete? (or '<' to go back): ").strip()
            if raw == "<":
                break
            try:
                findNote = int(raw)
                idx = findNote - 1
                if 0 <= idx < len(allNotes):
                    removed = allNotes.pop(idx)
                    print(f"Note Deleted Successfully: {removed}")
                else:
                    print("Note Not Found. Try again.")
            except ValueError:
                print("Please enter a valid note number or '<'.")

    elif selection == "4":
        while True:
            if not allNotes:
                print("No notes to update.")
                break
            for index, item in enumerate(allNotes, start=1):
                print(f"{index}. {item}")
            raw = input("Which Note You want to update? (or '<' to go back):").strip()
            if raw == "<":
                break
            try:
                findNote = int(raw)
                idx = findNote - 1
                if 0 <= idx < len(allNotes):
                    updateNote = input("Enter Updated Note: (or '< ' to cancel)")
                    if updateNote.strip() != "<":
                        allNotes[idx] = updateNote
                        print(f"Note Updated")
                    else:
                        print("Not can not updated")
                else:
                    print("Not Not Found")
            except ValueError:
                print("Please enter a valid note number or '<'.")

    else:
        print("Your Select The Wrong Option...")
        print("Please Try Again\n")
