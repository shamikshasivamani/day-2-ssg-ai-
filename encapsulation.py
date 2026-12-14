class library:
    def __init__(self,book_name, author,copies):
        self.__book_name=book_name
        self.__author=author
        self.__available_copies=copies
    def borrow_book(self):
        if self.__available_copies >0:
            self.__available_copies=self.__available_copies-1
            print("Book borrowed")
        else:
            print("No copies available") 
    def return_book(self):
        self.__available_copies=self.__available_copies+1
        print("Book returned")
    def get_copies(self):
        print("Available copies:",self.__available_copies)
name=input("Enter book name: ")
author=input("Enter author name: ")
copies=int(input("Enter number of copies: "))
b1 = library(name,author,copies)
b1.get_copies()
b1.borrow_book()
b1.get_copies()
b1.return_book()
b1.get_copies()
b1.__available_copies=50
b1.get_copies()

    