"""My notes script. Notes are kept in notes.json, next to this file."""
import json
from datetime import date
from pathlib import Path

NOTES_FILE = Path(__file__).parent / "notes.json"


def load_notes(path):
    """Return the list of notes from the file. No file yet? Return []."""
    pass


def save_notes(notes, path):
    """Write the list of notes to the file as JSON."""
    pass


def add_note(notes, text):
    """Add {"id": 1, "text": ..., "date": ...} to the list. Return the new note."""
    pass


def find_notes(notes, word):
    """Return the notes that contain the word. Capital or small letters don't matter."""
    pass


def delete_note(notes, note_id):
    """Remove the note with this id. Return True if it was there, otherwise False."""
    pass


def show(notes):
    if not notes:
        print("No notes found.")
    for note in notes:
        print(f"{note['id']}. {note['text']}  ({note['date']})")


def main():
    notes = load_notes(NOTES_FILE)
    while True:
        choice = input("\n1 Add  2 List  3 Search  4 Delete  5 Exit: ").strip()
        if choice == "1":
            note = add_note(notes, input("Note: ").strip())
            save_notes(notes, NOTES_FILE)
            print("Saved note", note["id"])
        elif choice == "2":
            show(notes)
        elif choice == "3":
            show(find_notes(notes, input("Word: ").strip()))
        elif choice == "4":
            number = input("Note number: ").strip()
            if number.isdigit() and delete_note(notes, int(number)):
                save_notes(notes, NOTES_FILE)
                print("Deleted")
            else:
                print("No note with that number.")
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Please type a number from 1 to 5.")


if __name__ == "__main__":
    main()