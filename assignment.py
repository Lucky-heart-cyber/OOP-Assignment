
class Publication:
    """
    A base class representing a published work.
    It serves as a parent class for more specific types of publications.
    """
    def __init__(self, title: str, author: str, publisher: str):
        """
        Constructor for the Publication class.
        
        Args:
            title (str): The title of the publication.
            author (str): The author of the publication.
            publisher (str): The publisher of the publication.
        """
        self.title = title
        self.author = author
        self.publisher = publisher

    def display_info(self):
        """
        A general method to display basic information.
        This method can be used by any child class that inherits from Publication.
        """
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Publisher: {self.publisher}")


class Book(Publication):
    """
    A class representing a Book.
    It inherits from Publication and adds book-specific attributes and methods.
    This is an example of an "is-a" relationship (a Book is a Publication).
    """
    def __init__(self, title: str, author: str, publisher: str, pages: int, genre: str):
        """
        Constructor for the Book class.
        
        Args:
            title (str): The title of the book.
            author (str): The author of the book.
            publisher (str): The publisher of the book.
            pages (int): The total number of pages in the book.
            genre (str): The genre of the book.
        """
        # Call the constructor of the parent class (Publication) to initialize its attributes.
        super().__init__(title, author, publisher)
        self.pages = pages
        self.genre = genre
        self.current_page = 1 # A book starts at page 1
        self.is_open = False

    def open_book(self):
        """Sets the book's state to open."""
        self.is_open = True
        print(f"'{self.title}' is now open.")

    def close_book(self):
        """Sets the book's state to closed."""
        self.is_open = False
        print(f"'{self.title}' is now closed.")

    def read(self, pages_to_read: int):
        """
        Simulates reading a number of pages and updates the current page.
        This method is unique to the Book class and encapsulates the reading logic.
        """
        if not self.is_open:
            print("You must open the book before you can read it!")
            return

        print(f"Reading {pages_to_read} pages of '{self.title}'...")
        self.current_page += pages_to_read
        if self.current_page > self.pages:
            self.current_page = self.pages
        
        print(f"You are now on page {self.current_page} of {self.pages}.")


class Magazine(Publication):
    """
    A class representing a Magazine.
    It also inherits from Publication but has different attributes than a Book.
    """
    def __init__(self, title: str, author: str, publisher: str, issue_number: int, topic: str):
        """
        Constructor for the Magazine class.
        
        Args:
            title (str): The title of the magazine.
            author (str): The editor or main author.
            publisher (str): The publisher of the magazine.
            issue_number (int): The issue number of the magazine.
            topic (str): The main topic (e.g., "Science", "Fashion").
        """
        super().__init__(title, author, publisher)
        self.issue_number = issue_number
        self.topic = topic

    # We can override the parent's display_info method to add more details
    def display_info(self):
        """
        Overrides the parent method to display magazine-specific info.
        """
        super().display_info() # Call the parent method first
        print(f"Topic: {self.topic}")
        print(f"Issue: #{self.issue_number}")


# --- Let's bring the classes to life! ---

print("--- Creating a Book Object ---")
my_book = Book(
    title="The Hobbit", 
    author="J.R.R. Tolkien", 
    publisher="George Allen & Unwin", 
    pages=310, 
    genre="Fantasy"
)
my_book.display_info()
print("-" * 20)
my_book.read(10) # Try to read before opening
my_book.open_book()
my_book.read(25)
my_book.read(50)
my_book.close_book()
print("\n" + "="*40 + "\n")


print("--- Creating a Magazine Object ---")
my_magazine = Magazine(
    title="National Geographic",
    author="Susan Goldberg (Editor)",
    publisher="National Geographic Society",
    issue_number=12,
    topic="Nature & Science"
)
my_magazine.display_info() # This calls the overridden method in the Magazine class
