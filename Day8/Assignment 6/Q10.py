# Q10.Create a class Book with title and author.Add a method to display book details.

class Book:
    def __init__(self,Title:str,Author:str):
        self.title=Title
        self.author=Author

    def display_book(self):
        print("--Book Details--")
        print(f"Title : {self.title}")
        print(f"Author : {self.author}")

b1=Book("Shyam chi Aai","Sane Guruji")
b1.display_book()