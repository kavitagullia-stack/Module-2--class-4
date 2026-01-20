#Create a class for LBMS first property needed as booklist and second as name of book.
class Library:
    def __init__(self,Booklist,Name):
        self.Booklist= Booklist
        self.Name= Name
        self.lendict={}
    def displaybooks(self):
        print(f"We have following book in our library {self.Name} ")
        for book in self.Booklist:
            print(book)
    def lendbooks(self,user,book):
        if book not in self.lendict.keys():
            self.lendict.update({book:user})
            print("Lender book database has been updated now you can take the book.")
        else:
            print(f"Book is already been used by {self.lendict[book]}")
    def addbook(self,book):
        self.Booklist.append(book)
        print("Book has been added to the book list")
    def returnbook(self,book):
        self.lendict.pop(book)
books=Library(["English","Hindi","Science","social science","Maths"],"Subject books")
while(True):
    print(f"Welcome to the {books.Name} . enter your choice to continue ")
    print("1. displaybooks ")
    print("2. Lend a book")
    print("3. Add a book")
    print("4. Return  a book")
    userchoice = input()
    if userchoice not in ["1","2","3","4"]:
        print("Please Enter a valid option")
        continue
    else:
        userchoice=int(userchoice)
    if userchoice==1:
        books.displaybooks()
    elif userchoice==2:
        book=input("Enter the name of the book you want to lend")
        user= input("Enter your name")
        books.lendbooks (book,user)
    elif userchoice==3:
        book=input("Enter the name of the yuo want to add")
        books.addbook(book)
    elif userchoice==4:
        book=input("Enter the name of the book you want to return")
        books.returnbook(book)
    else:
        print("Not a valid choice")
    