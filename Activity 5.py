class book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.is_borrowed=False
    def borrow(self):
        if self.is_borrowed:
            print(f"The book '{self.title}' is already borrowed.")
        else:
            self.is_borrowed=True
            print(f"You have borrowed the book '{self.title}'.")
    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed=False
            print(f"You have returned the book '{self.title}'.")
        else:
            print(f"The book '{self.title}' was not borrowed.")

b1=book("The Great Gatsby","F. Scott Fitzgerald")
b2=book("To Kill a Mockingbird","Harper Lee")
b3=book("1984","George Orwell")
b1.borrow()
b2.borrow()
b3.borrow()
b1.return_book() 
b2.return_book()
b3.return_book() 