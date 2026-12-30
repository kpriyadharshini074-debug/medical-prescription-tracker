# ============================================================
# Project   : Medical Prescription Tracker in Hospitals
# Subject   : Data Structures
# Language  : Python 3
# Structure : Singly Linked List (built manually, no libraries)
#
# Each prescription is stored in a node. Every node keeps the
# prescription data and a pointer to the next node. The last
# node points to None, which represents NULL.
# ============================================================

import sys


# ------------------------------------------------------------
# Prescription record
# ------------------------------------------------------------

class Prescription:
    """One medical prescription stored inside a linked-list node."""

    def __init__(
        self,
        prescription_id,
        patient_id,
        patient_name,
        doctor_name,
        medicine_name,
        dosage,
        prescription_date,
        duration,
    ):
        self.prescription_id = prescription_id
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.doctor_name = doctor_name
        self.medicine_name = medicine_name
        self.dosage = dosage
        self.prescription_date = prescription_date
        self.duration = duration


class Node:
    """
    A single node of the singly linked list.

    data : Prescription object
    next : link to the next node, or None if this is the last node
    """

    def __init__(self, data):
        self.data = data
        self.next = None


# ------------------------------------------------------------
# Singly linked list
# ------------------------------------------------------------

class PrescriptionLinkedList:
    """
    Singly linked list of prescription nodes.

    head  : first node, or None when the list is empty
    count : number of nodes currently in the list

    New prescriptions are inserted at the end, so the list
    stays in the order the records were added.
    """

    def __init__(self):
        self.head = None
        self.count = 0

    def is_empty(self):
        return self.head is None

    def insert_at_end(self, prescription):
        """
        Add a new node at the end of the list. Time: O(n).

        If the list is empty, the new node becomes HEAD.
        Otherwise the list is traversed until the last node,
        and that node's next pointer is set to the new node.
        """
        new_node = Node(prescription)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

        self.count += 1

    def find_by_prescription_id(self, prescription_id):
        """
        Linear search by prescription ID. Time: O(n).

        Returns (prescription, position) where position starts at 1
        from HEAD. Returns (None, -1) when the ID is not present.
        """
        current = self.head
        position = 1
        target = prescription_id.casefold()

        while current is not None:
            if current.data.prescription_id.casefold() == target:
                return current.data, position
            current = current.next
            position += 1

        return None, -1

    def search_by_patient_id(self, patient_id):
        """
        Linear search by patient ID. Time: O(n).

        One patient may have many prescriptions, so every node
        is checked. Matches are printed during the traversal.
        Returns the number of matches.
        """
        current = self.head
        position = 1
        found = 0
        target = patient_id.casefold()

        while current is not None:
            if current.data.patient_id.casefold() == target:
                found += 1
                print(f"\nMatch {found}  |  Node position from HEAD: {position}")
                print_prescription(current.data)
            current = current.next
            position += 1

        return found

    def delete_by_prescription_id(self, prescription_id):
        """
        Delete the node with the given prescription ID. Time: O(n).

        Three cases are handled:
          1. The list is empty.
          2. The matching node is HEAD.
          3. The matching node is in the middle or at the end.
        Unlinking is done by changing the previous node's next pointer.
        """
        if self.head is None:
            return False

        target = prescription_id.casefold()

        # Case 2: delete the first node.
        if self.head.data.prescription_id.casefold() == target:
            self.head = self.head.next
            self.count -= 1
            return True

        # Case 3: delete a later node. Keep the previous node so
        # its next pointer can skip the deleted node.
        previous = self.head
        current = self.head.next

        while current is not None:
            if current.data.prescription_id.casefold() == target:
                previous.next = current.next
                self.count -= 1
                return True
            previous = current
            current = current.next

        return False

    def display_all(self):
        """Traverse from HEAD and print every prescription. Time: O(n)."""
        if self.head is None:
            print("\nNo prescriptions in the list. HEAD -> NULL")
            return

        print(f"\nAll prescriptions  |  Total nodes: {self.count}")
        print("Order: from HEAD (oldest added) toward NULL (latest added)")

        current = self.head
        position = 1
        while current is not None:
            print(f"\nNode {position}")
            print_prescription(current.data)
            current = current.next
            position += 1

    def display_linked_list(self):
        """
        Show the chain of nodes and each next pointer.
        This view is meant to explain the data structure.
        """
        print("\n---------- Linked List Representation ----------")

        if self.head is None:
            print("HEAD -> NULL")
            print("The list has no nodes.")
            print("------------------------------------------------")
            return

        # Compact chain: HEAD -> id -> id -> NULL
        labels = []
        current = self.head
        while current is not None:
            labels.append(current.data.prescription_id)
            current = current.next
        chain = " -> ".join(labels)
        print(f"HEAD -> {chain} -> NULL")
        print(f"Total nodes: {self.count}")
        print()

        current = self.head
        position = 1
        while current is not None:
            prescription = current.data
            if current.next is None:
                next_text = "NULL"
            else:
                next_id = current.next.data.prescription_id
                next_text = f"Node {position + 1} ({next_id})"

            print(f"Node {position}")
            print(f"  Data (Prescription ID) : {prescription.prescription_id}")
            print(f"  Patient ID             : {prescription.patient_id}")
            print(f"  Patient Name           : {prescription.patient_name}")
            print(f"  Doctor Name            : {prescription.doctor_name}")
            print(f"  Medicine Name          : {prescription.medicine_name}")
            print(f"  Dosage                 : {prescription.dosage}")
            print(f"  Prescription Date      : {prescription.prescription_date}")
            print(f"  Duration               : {prescription.duration} day(s)")
            print(f"  Next                   : {next_text}")
            print()
            current = current.next
            position += 1

        print("The last node points to NULL, so traversal stops there.")
        print("------------------------------------------------")


# ------------------------------------------------------------
# Input validation
# ------------------------------------------------------------

def is_leap_year(year):
    """A year is a leap year when it is divisible by 4, with the
    usual century rule (divisible by 400, but not by 100 alone)."""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


def is_valid_date(date_text):
    """Return True when date_text is a real date in DD-MM-YYYY form."""
    parts = date_text.split("-")
    if len(parts) != 3:
        return False
    if not all(part.isdigit() for part in parts):
        return False

    day_text, month_text, year_text = parts
    if len(day_text) != 2 or len(month_text) != 2 or len(year_text) != 4:
        return False

    day = int(day_text)
    month = int(month_text)
    year = int(year_text)

    if year < 2000 or year > 2100:
        return False
    if month < 1 or month > 12:
        return False

    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap_year(year):
        days_in_month[1] = 29

    return 1 <= day <= days_in_month[month - 1]


def is_valid_id(value):
    """IDs may contain letters, digits, hyphen, and underscore."""
    if not (1 <= len(value) <= 20):
        return False
    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_"
    return all(character in allowed for character in value)


def is_valid_person_name(value):
    """Names may contain letters, spaces, dots, apostrophes, and hyphens."""
    if not (2 <= len(value) <= 40):
        return False
    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ .'-"
    has_letter = any(character.isalpha() for character in value)
    return has_letter and all(character in allowed for character in value)


def is_valid_medicine(value):
    """Medicine names may also contain digits (for example, Vitamin B12)."""
    if not (2 <= len(value) <= 40):
        return False
    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .'-"
    has_letter = any(character.isalpha() for character in value)
    return has_letter and all(character in allowed for character in value)


def is_valid_dosage(value):
    """Dosage is short free text such as '500 mg' or '1 tablet twice a day'."""
    if not (1 <= len(value) <= 40):
        return False
    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .%/-"
    return all(character in allowed for character in value)


def read_line(prompt):
    """Read one line. Re-raise Ctrl+C and end-of-input to the main loop."""
    try:
        return input(prompt)
    except EOFError:
        raise
    except KeyboardInterrupt:
        raise


def read_valid(prompt, checker, error_message):
    """Keep asking until the checker accepts the input."""
    while True:
        value = read_line(prompt).strip()
        if checker(value):
            return value
        print(error_message)


def read_id(prompt):
    return read_valid(
        prompt,
        is_valid_id,
        "  Invalid ID. Use 1 to 20 letters, digits, '-' or '_'. Example: RX-1001",
    )


def read_person_name(prompt):
    return read_valid(
        prompt,
        is_valid_person_name,
        "  Invalid name. Use 2 to 40 letters, spaces, dots, or hyphens.",
    )


def read_medicine(prompt):
    return read_valid(
        prompt,
        is_valid_medicine,
        "  Invalid medicine name. Use 2 to 40 letters, digits, spaces, or hyphens.",
    )


def read_dosage(prompt):
    return read_valid(
        prompt,
        is_valid_dosage,
        "  Invalid dosage. Use up to 40 letters, digits, spaces, or . % / -",
    )


def read_date(prompt):
    return read_valid(
        prompt,
        is_valid_date,
        "  Invalid date. Use DD-MM-YYYY between 2000 and 2100. Example: 30-12-2026",
    )


def read_duration(prompt):
    """Duration is a whole number of days from 1 to 3650."""

    def checker(value):
        return value.isdigit() and 1 <= int(value) <= 3650

    text = read_valid(
        prompt,
        checker,
        "  Invalid duration. Enter a whole number of days from 1 to 3650.",
    )
    return int(text)


def read_confirmation(prompt):
    while True:
        value = read_line(prompt).strip().casefold()
        if value in ("y", "yes"):
            return True
        if value in ("n", "no"):
            return False
        print("  Please enter y or n.")


# ------------------------------------------------------------
# Display helpers
# ------------------------------------------------------------

def print_banner():
    print()
    print("=" * 60)
    print("     MEDICAL PRESCRIPTION TRACKER IN HOSPITALS")
    print("     Data Structure : Singly Linked List")
    print("=" * 60)
    print("Records stay in memory and are lost when the program ends.")


def print_menu():
    print()
    print("-" * 60)
    print("MENU")
    print("-" * 60)
    print("  1. Add a new prescription")
    print("  2. View all prescriptions")
    print("  3. Search prescription by Patient ID")
    print("  4. Search prescription by Prescription ID")
    print("  5. Update prescription details")
    print("  6. Delete prescription")
    print("  7. Display prescriptions in the linked list")
    print("  8. Exit")
    print("-" * 60)


def print_prescription(prescription):
    print("-" * 52)
    print(f"  Prescription ID   : {prescription.prescription_id}")
    print(f"  Patient ID        : {prescription.patient_id}")
    print(f"  Patient Name      : {prescription.patient_name}")
    print(f"  Doctor Name       : {prescription.doctor_name}")
    print(f"  Medicine Name     : {prescription.medicine_name}")
    print(f"  Dosage            : {prescription.dosage}")
    print(f"  Prescription Date : {prescription.prescription_date}")
    print(f"  Duration          : {prescription.duration} day(s)")
    print("-" * 52)


def read_menu_choice():
    value = read_line("Choose an option (1-8): ").strip()
    if value.isdigit() and 1 <= int(value) <= 8:
        return int(value)
    print("Invalid choice. Please enter a number from 1 to 8.")
    return None


# ------------------------------------------------------------
# Menu operations
# ------------------------------------------------------------

def add_prescription(tracker):
    print("\n----- Add a New Prescription -----")
    print("Prescription ID cannot be changed later and must be unique.")

    prescription_id = read_id("Enter Prescription ID : ")
    existing, _position = tracker.find_by_prescription_id(prescription_id)
    if existing is not None:
        print(f"Prescription ID '{existing.prescription_id}' already exists.")
        print("Add cancelled. Use a different Prescription ID.")
        return

    patient_id = read_id("Enter Patient ID       : ")
    patient_name = read_person_name("Enter Patient Name     : ")
    doctor_name = read_person_name("Enter Doctor Name      : ")
    medicine_name = read_medicine("Enter Medicine Name    : ")
    dosage = read_dosage("Enter Dosage           : ")
    prescription_date = read_date("Enter Date (DD-MM-YYYY): ")
    duration = read_duration("Enter Duration (days)  : ")

    prescription = Prescription(
        prescription_id,
        patient_id,
        patient_name,
        doctor_name,
        medicine_name,
        dosage,
        prescription_date,
        duration,
    )
    tracker.insert_at_end(prescription)

    print("\nPrescription added at the end of the linked list.")
    print_prescription(prescription)


def view_all(tracker):
    print("\n----- All Prescriptions -----")
    tracker.display_all()


def search_by_patient(tracker):
    print("\n----- Search by Patient ID -----")
    if tracker.is_empty():
        print("The list is empty. Nothing to search.")
        return

    patient_id = read_id("Enter Patient ID: ")
    print(f"\nTraversing the linked list for Patient ID '{patient_id}'...")
    found = tracker.search_by_patient_id(patient_id)
    if found == 0:
        print(f"No prescription found for Patient ID '{patient_id}'.")
    else:
        print(f"\n{found} prescription(s) found for Patient ID '{patient_id}'.")


def search_by_prescription(tracker):
    print("\n----- Search by Prescription ID -----")
    if tracker.is_empty():
        print("The list is empty. Nothing to search.")
        return

    prescription_id = read_id("Enter Prescription ID: ")
    prescription, position = tracker.find_by_prescription_id(prescription_id)
    if prescription is None:
        print(f"No prescription found with ID '{prescription_id}'.")
        return

    print(f"\nFound at node position {position} (counting from HEAD).")
    print_prescription(prescription)


def update_prescription(tracker):
    print("\n----- Update Prescription -----")
    if tracker.is_empty():
        print("The list is empty. Nothing to update.")
        return

    prescription_id = read_id("Enter Prescription ID to update: ")
    prescription, position = tracker.find_by_prescription_id(prescription_id)
    if prescription is None:
        print(f"No prescription found with ID '{prescription_id}'.")
        return

    print(f"\nCurrent record at node position {position}:")
    print_prescription(prescription)
    print("Prescription ID is the key, so it cannot be edited.")
    print("The same node is updated in place. Links are not changed.")

    while True:
        print("\nWhich field do you want to update?")
        print("  1. Patient ID")
        print("  2. Patient Name")
        print("  3. Doctor Name")
        print("  4. Medicine Name")
        print("  5. Dosage")
        print("  6. Prescription Date")
        print("  7. Duration")
        print("  8. Finish update")
        choice = read_line("Choose a field (1-8): ").strip()

        if choice == "1":
            prescription.patient_id = read_id("Enter new Patient ID       : ")
        elif choice == "2":
            prescription.patient_name = read_person_name("Enter new Patient Name     : ")
        elif choice == "3":
            prescription.doctor_name = read_person_name("Enter new Doctor Name      : ")
        elif choice == "4":
            prescription.medicine_name = read_medicine("Enter new Medicine Name    : ")
        elif choice == "5":
            prescription.dosage = read_dosage("Enter new Dosage           : ")
        elif choice == "6":
            prescription.prescription_date = read_date("Enter new Date (DD-MM-YYYY): ")
        elif choice == "7":
            prescription.duration = read_duration("Enter new Duration (days)  : ")
        elif choice == "8":
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")
            continue

        print("Field updated.")

    print("\nUpdated record:")
    print_prescription(prescription)


def delete_prescription(tracker):
    print("\n----- Delete Prescription -----")
    if tracker.is_empty():
        print("The list is empty. Nothing to delete.")
        return

    prescription_id = read_id("Enter Prescription ID to delete: ")
    prescription, position = tracker.find_by_prescription_id(prescription_id)
    if prescription is None:
        print(f"No prescription found with ID '{prescription_id}'.")
        return

    print(f"\nThis record is at node position {position}:")
    print_prescription(prescription)
    confirmed = read_confirmation("Delete this prescription? (y/n): ")
    if not confirmed:
        print("Delete cancelled. The node was not removed.")
        return

    deleted = tracker.delete_by_prescription_id(prescription_id)
    if deleted:
        print(f"Prescription '{prescription.prescription_id}' was unlinked and deleted.")
        print(f"Nodes remaining: {tracker.count}")
    else:
        print("Delete failed. The prescription was not found.")


# ------------------------------------------------------------
# Program entry
# ------------------------------------------------------------

def main():
    tracker = PrescriptionLinkedList()
    print_banner()

    while True:
        print_menu()
        try:
            choice = read_menu_choice()
        except (EOFError, KeyboardInterrupt):
            print("\n\nProgram stopped. Thank you for using the tracker.")
            return

        try:
            if choice == 1:
                add_prescription(tracker)
            elif choice == 2:
                view_all(tracker)
            elif choice == 3:
                search_by_patient(tracker)
            elif choice == 4:
                search_by_prescription(tracker)
            elif choice == 5:
                update_prescription(tracker)
            elif choice == 6:
                delete_prescription(tracker)
            elif choice == 7:
                print("\n----- Linked List Display -----")
                tracker.display_linked_list()
            elif choice == 8:
                print("\nThank you for using the Medical Prescription Tracker.")
                print("All in-memory nodes are released when the program ends.")
                break
        except (EOFError, KeyboardInterrupt):
            print("\n\nProgram stopped. Thank you for using the tracker.")
            return


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        # Happens only when output is piped and the reader closes early.
        sys.stdout.close()
