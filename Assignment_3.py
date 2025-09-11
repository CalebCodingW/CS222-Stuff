
# NOTES FOR ASSIGNMENT 3:
# Create a new repository named CS222_Assignment3 for this assignment. You will be using a file similar to people.txt Download people.txtas input to your Python program. The file contains student information in the format `studentId,lastName,firstName,major,gpa`
# Each line contains information about one student. Your program should use a dictionary to store all the information in the file. Use the studentId as the key and a list, that contains lastName, firstName, major, and gpa, as the value for each of the dictionary items.
# Once the data from the file has been stored in a dictionary, your program should present the user with a menu
# Choose an option:
# 1) Search by Last Name
# 2) Search by Major
# 3) Quit
# Your program should run until the user chooses to quit. When the user selects one of the two search options, prompt the user for the search criteria (e.g. Enter last name to search for: ).
# Your program should print all 5 fields for each of the search results. For example, if you search by last name for Smith, then your program should print all 5 fields for all people whose last name is Smith.

def main():
    people_dict = {
        "Alice": {
            "studentId": "12345678",
            "lastName": "Smith",
            "firstName": "Alice",
            "major": "Chemistry",
            "gpa": "3.92"
        },
        "Bob": {
            "studentId": "65432178",
            "lastName": "Jones",
            "firstName": "Bob",
            "major": "Math",
            "gpa": "3.30"
        },
        "Carol": {
            "studentId": "77774443",
            "lastName": "Pollard",
            "firstName": "Carol",
            "major": "Math",
            "gpa": "3.9"
        },
        "Alex": {
            "studentId": "13254768",
            "lastName": "John",
            "firstName": "Alex",
            "major": "CS",
            "gpa": "4.0"
        },
        "Caleb": {
            "studentId": "71420055",
            "lastName": "Wilson",
            "firstName": "Caleb",
            "major": "CS",
            "gpa": "3.7"
        }
    }
    while True:
        print("1. Search by Students Last Name")
        print("2. Search by Student Major")
        print("3. Quit Program")
        choice = input("Choice: ")
        if choice == "1":
            last = input("Last name: ")
            for p in people_dict.values():
                if last == p["lastName"]:
                    print("ID:", p["studentId"], "Last name:", p["lastName"], "First name:", p["firstName"], "Major:", p["major"], "Gpa:", p["gpa"])
        elif choice == "2":
            major = input("Major: ")
            for p in people_dict.values():
                if major == p["major"]:
                    print("ID:", p["studentId"], "Last name:", p["lastName"], "First name:", p["firstName"], "Major:", p["major"], "Gpa:", p["gpa"])
        elif choice == "3":
            break
main()