# Q12.Create a class Author with name.Create a class Book that has an Author object.
# Display book and author details

class Author:
    def __init__(self,Author:str):
        self.author=Author

    def print_author_details(self):
        print(f"Author name : {self.author}")


class Book:
    def __init__(self,Book:str,A1:Author):
        self.book=Book
        self.author=A1

    def print_book_details(self):
        print(f"Book name : {self.book}")
        self.author.print_author_details()

a1=Author("Sane Guruji")
b1=Book("Shyam chi Aai",a1)
b1.print_book_details()