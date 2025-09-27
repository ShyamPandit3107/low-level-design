import member
import library_management_system.book as book
from typing import Dict
from dataclasses import dataclass

@dataclass
class IsbnQuantity:
    isbn:str
    quantity:int


class Library:
    def __init__(self):
        self.books:Dict[str,IsbnQuantity] = {}
        self.members:list[int]= {}

    def add_book(self,book:book.Book):
        if book.isbn in self.books:
            self.books[book.isbn].quantity += 1
        else:
            self.books[book.isbn] = IsbnQuantity(book.isbn,1)
        print(f"Book {book.title} added to the library.")
    def remove_book(self,book:book.Book):
        if book.isbn in self.books:
            if self.books[book.isbn].quantity > 1:
                self.books[book.isbn].quantity -= 1
            else:
                del self.books[book.isbn]
            print(f"Book {book.title} removed from the library.")
        else:
            print("This book is not available in the library.")
    def register_member(self,member:member.Member):
        if member.member_id not in self.members:
            self.members[member.member_id] = member
            print(f"Member {member.name} registered successfully.")
        else:
            print("Member with this ID already exists.")
    def deregister_member(self,member:member.Member):
        if member.member_id in self.members:
            del self.members[member.member_id]
            print(f"Member {member.name} deregistered successfully.")
        else:
            print("No member found with this ID.")
    def lend_book(self,member:member.Member,book:book.Book):
        if book.isbn in self.books and self.books[book.isbn].quantity > 0:
            member.borrow_book(book)
            self.books[book.isbn].quantity -= 1
            print(f"Book {book.title} lent to member {member.name}.")
        else:
            print("This book is not available for lending.")
    def receive_book(self,member:member.Member,book:book.Book):
        member.return_book(book)
        if book.isbn in self.books:
            self.books[book.isbn].quantity += 1
        else:
            self.books[book.isbn] = IsbnQuantity(book.isbn,1)
        print(f"Book {book.title} returned by member {member.name}.")