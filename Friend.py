from Birthday import Birthday

class Person:

    def __init__(self, first_name, last_name):
        """A person is defined by a first and last name, a birthday in the
        form (month, day), and a city they live in. Additional fields may
        be added here later. A new object requires only a first and last
        name to instatiate. The remaining fields can be set later using
        the corresponding mutator methods."""
        self.first_name = first_name
        self.last_name = last_name
        self._birthday = None
        self.email_address = None
        self.nickname = None
        self.street_address = None
        self.city = None
        self.state = None
        self.zip = None
        self.phone = None

    def introduce(self):
        """Simple way for a person object to introduce itself."""
        print(
            f"Hello, my name is {self.first_name} and my birthday is on {self.say_birthday()}"
        )

    def set_birthday(self, month, day):
        """Mutator for birthday. Uses our very own Birthday class."""
        self._birthday = Birthday(month, day)
    
    def get_birthday(self):
        """
        Returns a conversational string with someone's birthday. For example, if the
        birthday is on 6/29, the method should return the string "29th of June".
        """
        # List of month names, in order
        month_names = [
            "January", "February", "March", "April",
            "May", "June", "July", "August",
            "September","October", "November", "December"
        ]

        if self._birthday == None:
            return None

        # pull month and day from Birthday object
        m = self._birthday.get_month()

        d = self._birthday.get_day()
        d_string = str(d)
        
        result = d_string + " of " + month_names[m - 1]
        return result
    
    def days_until_birthday(self):
        return self._birthday.days_until()
        
    def set_city(self, city):
        """Mutator for city."""
        self.city = city

    def get_email(self):
        """Accessor for email"""
        return self.email_address
    
    def set_email(self, email):
        """Mutator for email"""
        self.email_address = email

    def get_nickname(self):
        """Accessor for nickname"""
        return self.nickname
    
    def set_nickname(self, nickname):
        """Mutator for nickname"""
        self.nickname = nickname

    def get_address(self):
        """Accessor for address"""
        return self.street_address

    def set_address(self, address):
        """Mutator for street_address"""
        self.street_address = address

    def get_city(self):
        """Accessor for city"""
        return self.city
    
    def set_city(self, city):
        """Mutator for city"""
        self.city = city

    def get_state(self):
        """Accessor for state"""
        return self.state
    
    def set_state(self, state):
        """Mutator for state"""
        self.state = state

    def get_zip(self):
        """Accessor for zip"""
        return self.zip
    
    def set_zip(self, zip):
        """Mutator for zip"""
        self.zip = zip

    def get_phone(self):
        """Accessor for phone"""
        return self.phone
    
    def set_phone(self, phone):
        """Mutator for phone"""
        self.phone = phone

    def get_first_name(self):
        """Accessor for first name"""
        return self.first_name
    
    def set_first_name(self, new_firstName):
        """Setter for first name"""
        self.first_name = new_firstName

    def get_last_name(self):
        """Accessor for last name"""
        return self.last_name
    
    def set_last_name(self, new_lastName):
        """Setter for first name"""
        self.last_name = new_lastName
    
    def get_array_data(self):
        '''
        Get Array Representation of Friend object
        '''
        first_name = self.first_name
        if first_name is None:
            first_name = ""

        last_name = self.last_name
        if last_name is None:
            last_name = ""

        birthday = self._birthday
        if birthday is None:
            birthday = ""
        else:
            birthday = str(self._birthday.get_month()) + "/" + str(self._birthday.get_day())

        email = self.email_address
        if email is None:
            email = ""

        nickname = self.nickname
        if nickname is None:
            nickname = ""

        address = self.street_address
        if address is None:
            address = ""

        city = self.city
        if city is None:
            city = ""

        state = self.state
        if state is None:
            state = ""

        zipcode = self.zip
        if zipcode is None:
            zipcode = ""

        phone = self.phone
        if phone is None:
            phone = ""

        return [first_name, last_name, birthday, email, nickname, address, city, state, zipcode, phone]

    def __str__(self):
        """String representation for the object"""
        return f"[ {self.first_name} {self.last_name}]"
    
    def __lt__(self, other):
        """
        Return true if self's first name is alphabetically less than other's first name.
        """
        return self.first_name < other.first_name
