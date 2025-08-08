from Friend import Person
import os # Used to check that a CSV file exists to prevent errors

def initialPrompt():
    '''
    Function that outputs the initial state of the application.
    '''
    
    print("\n*** Friend Contacts Application ***")
    print("1 - Create new friend record")
    print("2 - Search for a friend")
    print("3 - Run reports")
    print("4 - Exit")

def option1Prompt():
    '''
    Function that outputs the prompts for Option 3.
    '''
    print("\n1.1 - Add a friend to the system.")
    print("1.2 - Load friends from a CSV file.")
    print("1.9 - Return to the previous menu")

def option2Prompt():
    '''
    Function that outputs the prompts for Option 2.
    '''
    print("\nWhat would you like to do now?")
    print("2.1 - Edit First Name")
    print("2.2 - Edit Last Name")
    print("2.3 - Edit Birthday")
    print("2.4 - Edit Email Address")
    print("2.5 - Edit Nickname")
    print("2.6 - Edit Street Address")
    print("2.7 - Edit City")
    print("2.8 - Edit State")
    print("2.9 - Edit ZIP Code")
    print("2.10 - Edit Phone")
    print("2.11 - Delete Friend")
    print("2.12 - Return to previous menu")

def option3Prompt():
    '''
    Function that outputs the prompts for Option 3.
    '''

    print("\n3.1 - List of friends alphabetically")
    print("3.2 - List of friends by upcoming birthdays")
    print("3.3 - Mailing labels for friends")
    print("3.9 - Return to the previous menu")

def loadFriend(fileName):
    # Logic to read the content of a CSV file
    with open(fileName, mode='r') as csvfile:

        # Variable to store the contents of the imported CSV file
        storage = []

        # Logic to loop through each line in the CSV file and store it inside the storage variable
        for line in csvfile:
            storage.append( line.split(',') )

        # Skip the header row
        reader = storage[1:]

        # Go through each row and append it to the friends_object variable
        for row in reader:
            # Set up the Person object, which will then be appended to the friends_object
            friend = Person(row[0], row[1])

            # Extract Birthday by splitting the birthday string into a list
            # Example: If Birthday is "12/9", then the list will be [12, 9]
            # Where index 0 is the month, index 1 is the day
            birthday = row[2].split('/')
            
            # This if statement ensures that there is a birthday entry in the data
            if len(birthday) == 2:
                month = birthday[0]
                day = birthday[1]

                # The month and day has to be of integer form otherwise program will give an error
                friend.set_birthday(int(month), int(day))

            # Set up the other fields
            friend.set_email(row[3])
            friend.set_nickname(row[4])
            friend.set_address(row[5])
            friend.set_city(row[6])
            friend.set_state(row[7])
            friend.set_zip(row[8])
            friend.set_phone(row[9])

            # Now that the friend object has been properly set up, it can be appended to the friends_object variable
            friends_object.append(friend)

# This variable will keep track of the user's request throughout the application.
userRequest = ""

# This variable is used to prepare the friends data to be stored inside the CSV file before the program exits
friends = [
    ['first_name','last_name','birthday','email_address','nickname','street_address','city','state','zip','phone']
]

# This variable will store the Friends in object form for easy data manipulation.
# Pre-populated for testing purposes
friends_object = [
    Person("dummy", "object"), # This dummy object exists to maintain the same index as the friends variable
]

# These variables will be used in Option 2
requestedFirstName = ""
requestedLastName = ""

# Load in friends data from friends_database.csv
loadFriend("friends_database.csv")

# This will allow the program to run indefinitely
while True: 

    if userRequest == "":
        '''
        This is the initial state of the application.

        This if statement will be skipped when the following has happened:
            - User had chosen an invalid option after choosing Option 3.
        It is entered during the following scenarios:
            - User has just opened up the application.
            - User has chose Option 4.
        '''

        initialPrompt()
        userRequest = input("\nEnter Your Choice (1-4): ")

    if userRequest == "1":
        '''
        This option allows creation of a new record for a single person by manually entering
        their information in the application. Or, you can load data for multiple friends from
        a csv file.
        '''
        option1Prompt()

        selection1Response = input("\nEnter Your Choice: ")

        if selection1Response == "1.1":
            '''
            This branch handles the creation of a new friend.
            Order of operation is:
                - Have the user input the friend's firstName and lastName
                - Store the friend's details in a Person object
                - Call Person object's get_array_data() and append it to the friends variable
            '''

            firstName = input("\nEnter your friend's first name: ")
            lastName = input("Enter your friend's last name: ")

            newFriend = Person(firstName, lastName)
            friends_object.append(newFriend)

            print("\nSuccessfully added " + newFriend.get_first_name() + " " + newFriend.get_last_name() + " to the system!")
            # print(newFriend.get_array_data()) - used for testing
        
        elif selection1Response == "1.2":
            fileName = input("\nEnter CSV File Name: ")

            if not os.path.exists(fileName):
                print("\n" + fileName + " does not exist.")

                userRequest = "1"
                continue

            else:
                loadFriend(fileName)

            print("\nFriends have been loaded into the system!")

        elif selection1Response == "1.9":
            print("\nReturning To Previous Menu...")

            # Reset the user request in order to bring them back to the initial state.
            userRequest = ""
            continue

        else:
            print("\nInvalid Action. Please Try Again.")
            userRequest = "1"
            continue

        # Reset the user request in order to bring them back to the initial state.
        userRequest = ""

    elif userRequest == "2" or userRequest == "2.0":
        '''
        If a friend is found, the user should have the option to edit the friend's record or
        delete it. Deletion should be a 2-step process.
        '''

        # This branch is only entered if the user entered "2" in the initial state.
        # userRequest is set to 2.0 only if the user is currently doing edits inside option 2.
        # This condition is added in order to prevent unnecessary name typing inside this option.
        if userRequest != "2.0":
            requestedFirstName = input("\nEnter your friend's first name: ")
            requestedLastName = input("Enter your friend's last name: ")

        # Go through each array while checking for matching firstName and lastName
        # This id variable will default to -1, which is not found
        # However, the id variable will contain the index of the friend from the array
        # if the friend has already been recorded.
        id = -1
        for i in range(1, len(friends_object)):
            firstName = friends_object[i].get_first_name()
            lastName = friends_object[i].get_last_name()

            # Check to see if both firstName and lastName matches
            if firstName == requestedFirstName and lastName == requestedLastName:
                id = i
        
        # Search is done, now check if friend is found or not
        if id != -1:

            if userRequest != "2.0":
                # This print statement is only triggered when the user enters option 2
                # Friend is found
                print("\nFriend found in the system!")

            option2Prompt()

            selection2Response = input("\nEnter Your Choice: ")

            friend = friends_object[id]

            if selection2Response == "2.1":
                # Code Logic For Changing First Name
                print("\nFriend's Full Name: " + friend.get_first_name() + " " + friend.get_last_name())

                editFirstName = input("Enter New First Name: ")

                friend.set_first_name(editFirstName)
                print("Friend's New Name: " + friend.get_first_name() + " " + friend.get_last_name())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.2":
                # Code Logic for Changing Last Name
                print("\nFriend's Full Name: " + friend.get_first_name() + " " + friend.get_last_name())

                editLastName = input("Enter New Last Name: ")

                friend.set_last_name(editLastName)
                print("Friend's New Name: " + friend.get_first_name() + " " + friend.get_last_name())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.3":
                # Code Logic for Changing Birthday

                if friend.get_birthday() == None:
                    print("\nNo Birthday Has Been Set")
                else:
                    print("\nFriend's Birthday: " + friend.get_birthday())

                editMonth = ""
                editDay = ""

                # This try block is used to ensure that the month is a number and not something else
                try:
                    editMonth = input("Enter New Month: ")

                    # This line would cause an error if the user did not enter an integer
                    testCase = int(editMonth) 
                except ValueError:
                    print("That is not a valid number. Please try again!")

                    # Bring the user back to the previous menu
                    userRequest = "2.0"
                    continue


                # This try block is used to ensure that the day is a number and not something else
                try:
                    editDay = input("Enter New Day in Month: ")

                    # This line would cause an error if the user did not enter an integer
                    testCase = int(editDay) 
                except ValueError:
                    print("That is not a valid number. Please try again!")

                    # Bring the user back to the previous menu
                    userRequest = "2.0"
                    continue

                # Now that we know editMonth and editDay is valid, it can be passed into the set_birthday
                # function as an integer without worrying about errors.
                friend.set_birthday(int(editMonth), int(editDay))

                print("Friend's New Birthday: " + friend.get_birthday())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.4":
                # Code Logic for Changing Email
                
                if friend.get_email() == None:
                    print("\nNo Email Has Been Set")
                else:
                    print("\nFriend's Email: " + friend.get_email())

                editEmail = input("Enter New Email: ")

                friend.set_email(editEmail)

                print("Friend's New Email: " + friend.get_email())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.5":
                # Code Logic for Changing Nickname
                
                if friend.get_nickname() == None:
                    print("\nNo Nickname Has Been Set")
                else:
                    print("\nFriend's Nickname: " + friend.get_nickname())

                editNickname = input("Enter New Nickname: ")

                friend.set_nickname(editNickname)

                print("Friend's New Nickname: " + friend.get_nickname())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.6":
                # Code Logic for Changing Address
                
                if friend.get_address() == None:
                    print("\nNo Address Has Been Set")
                else:
                    print("\nFriend's Address: " + friend.get_address())

                editAddress = input("Enter New Address: ")

                friend.set_address(editAddress)

                print("Friend's New Address: " + friend.get_address())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.7":
                # Code Logic for Changing City
                
                if friend.get_city() == None:
                    print("\nNo City Has Been Set")
                else:
                    print("\nFriend's City: " + friend.get_city())

                editCity = input("Enter New City: ")

                friend.set_city(editCity)

                print("Friend's New City: " + friend.get_city())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.8":
                # Code Logic for Changing State
                
                if friend.get_state() == None:
                    print("\nNo State Has Been Set")
                else:
                    print("\nFriend's State: " + friend.get_state())

                editState = input("Enter New State: ")

                friend.set_state(editState)

                print("Friend's New State: " + friend.get_state())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.9":
                # Code Logic for Changing ZIP Code
                
                if friend.get_zip() == None:
                    print("\nNo ZIP Code Has Been Set")
                else:
                    print("\nFriend's ZIP Code: " + friend.get_zip())

                editZip = input("Enter New ZIP Code: ")

                friend.set_zip(editZip)

                print("Friend's New ZIP Code: " + friend.get_zip())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.10":
                # Code Logic for Changing Phone
                
                if friend.get_phone() == None:
                    print("\nNo Phone Has Been Set")
                else:
                    print("\nFriend's Phone: " + friend.get_phone())

                editPhone = input("Enter New Phone: ")

                friend.set_phone(editPhone)

                print("Friend's New Phone: " + friend.get_phone())

                userRequest = "2.0"
                continue

            elif selection2Response == "2.11":

                # Code Logic For Deleting Friend Data
                delete = False

                print("\nYou have chosen the option to delete your Friend.")
                print("Are you sure about this?")
                print("   1. Yes")
                print("   2. No, take me back")
                userDecision = input("\nEnter Your Choice (1 or 2): ")

                if userDecision == "1":
                    # When this branch is entered, user has decided to remove their friend
                    
                    # Search through the system, once the friend has been found, remove that friend from the system.
                    for i in range(1, len(friends_object)):
                        friend = friends_object[i]

                        if friend.get_first_name() == requestedFirstName and friend.get_last_name() == requestedLastName:
                            friends_object.pop(i) # This removes the friend from the system.
                            break # This will ensure that the for loop stops

                    # This ensures that the variables are reset after the friend has been removed from the system
                    requestedFirstName = ""
                    requestedLastName = ""

                    print("\nFriend's data has been removed from the system.")

                    userRequest = ""
                    continue
                 
                else:
                    # When this branch is entered, user has decided not to remove friend
                    print("\nReturning To Previous Menu...")
                    
                    userRequest = "2.0"
                    continue

            elif selection2Response == "2.12":
                print("\nReturning To Previous Menu...")

                # Reset the user request in order to bring them back to the initial state.
                userRequest = ""
                continue
                
            else:
                print("\nInvalid Action. Please Try Again.")

                userRequest = "2"
                continue

        else:
            # Friend is not found
            print("\nFriend is not found in the system!")


        # Reset the user request in order to bring them back to the initial state.
        userRequest = ""

    elif userRequest == "3":
        '''
        This option will lead the user to the Report Section of the application.
        '''

        option3Prompt()

        selection3Response = input("\nEnter Your Choice: ")

        if selection3Response == "3.1":
            """
            Create a report that lists friends alphabetically.
            Order of operation:
                - Create a variable that copies friends
                - Sort the copied variable
                - Print the friends
            """

            sorted_friends = sorted(friends_object[1:])
            
            if len(sorted_friends) == 0:
                print("\nNo Friends Have Been Added To The System Yet.")
                print("Try This Feature Again After Adding At Least One Person.")

                userRequest = ""
                continue

            print("\nYour friends in alphabetical order: ")
            for i in range(0, len(sorted_friends)):
                print("   " + sorted_friends[i].get_first_name() + " " + sorted_friends[i].get_last_name())

            # Return the user back to option 3.
            userRequest = "3"
            continue

        elif selection3Response == "3.2":
            """
            Create a report that lists friends by upcoming birthdays.
            """

            # Prepare copy variable without dummy data
            real_friends = friends_object[1:]

            # Keep only the friends with a birthday
            filtered_real_friends = []
            for i in range(0, len(real_friends)):
                if real_friends[i].get_birthday() != None:
                    filtered_real_friends.append(real_friends[i])

            if len(filtered_real_friends) == 0:
                print("\nNo Birthdays Have Been Registered In The System Yet.")
                print("Try This Feature Again After Registering A Birthday To At Least One Friend.")

                userRequest = ""
                continue

            # Sort the friends based on the number of days until their birthdays
            # sorted() has the parameter "key", which indicates what property of the Person object it should use to sort with.
            sorted_friends = sorted(filtered_real_friends, key=Person.days_until_birthday)
            
            print("\nYour friends ordered by upcoming birthdays: ")
            for friend in sorted_friends:
                print("   " + friend.get_first_name() + " " + friend.get_last_name() + " - " + str(friend.days_until_birthday()) + " days")

            # Return the user back to option 3.
            userRequest = "3"
            continue

        elif selection3Response == "3.3":
            """
            Create a report with mailing labels for friends.
            """

            # Prepare the friends
            real_friends = friends_object[1:]
            
            if len(real_friends) == 0:
                print("\nNo Friends Have Been Added To The System Yet.")
                print("Try This Feature Again After Adding At Least One Person.")

                userRequest = ""
                continue

            print("\nYour friends' mailing labels:")
            for friend in real_friends:
                name = friend.get_first_name() + " " + friend.get_last_name()

                address = friend.get_address()
                if address == None:
                    address = "No Address Set"

                city = friend.get_city()
                if city == None:
                    city = "N/A"

                state = friend.get_state()
                if state == None:
                    state = "N/A"

                zipcode = friend.get_zip()
                if zipcode == None:
                    zipcode = "N/A"

                print("\n" + name)
                print(address)
                print(city + ", " +  state + " " + zipcode)

            # Return the user back to option 3.
            userRequest = "3"
            continue

        elif selection3Response == "3.9":
            print("\nReturning To Previous Menu...")

            # Reset the user request in order to bring them back to the initial state.
            userRequest = ""
            continue

        else:
            print("\nInvalid Action, Please Try Again")
            userRequest = "3"
            continue

    elif userRequest == "4":
        '''
        This option will exit the application safely.
        It will also save the the friends information into the csv file.
        '''

        # Here is the logic for saving friends data into CSV file using the friends variable

        # Move content in friends_object variable into friends variable
        for i in range(1, len(friends_object)):
            friend = friends_object[i]

            friends.append(friend.get_array_data())

        # Now that friends is populated, just write it into a CSV file
        with open("friends_database.csv", mode='w') as f:
            for row in friends:

                # Combine the array into a single string, where there is a ',' between each value in the string.
                line = ",".join(row)

                # Once the string is prepared, just append it to the CSV file.
                f.write(line)
        
        print("\nfriends_database.csv has been created/updated!")
        print("Exiting program. Goodbye!\n")
        break

    else:
        '''
        This branch is entered when a user enters an invalid option from the initial state
        of the application.
        '''

        print("\nInvalid Action, Please Try Again")
        # Reset the user request in order to bring them back to the initial state.
        userRequest = ""
        continue
