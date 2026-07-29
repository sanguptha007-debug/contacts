# contacts.py

contacts = {}

def add_contact(name, phone):
    contacts[name] = phone

def search_contacts(name):
    return contacts.get(name, "Not Found")

if __name__ == "__main__":
    add_contact("Arun", "9436284629")
    add_contact("Priya", "9845628654")  # Added missing digit
    
    # Fixed the function names below from search_contact to search_contacts
    print("Arun's number :- ", search_contacts("Arun"))
    print("Search Kabir :- ", search_contacts("Kabir"))
