from library_management_system.book import Book
class Member:
    def __init__(self,name,member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = [] # List to keep track of borrowed books
    def borrow_book(self,book:Book):
        self.borrowed_books.append(book.isbn)
    def return_book(self,book:Book):
        if book.isbn in self.borrowed_books:
            self.borrowed_books.remove(book.isbn)
        else:
            print("This book was not borrowed by the member.")