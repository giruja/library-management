
       
class Book:
    def __init__(self,title,author,isbn,total_copies):
        self.title=title
        self.author=author
        self.isbn=isbn
        self.total_copies=total_copies
        
    def book_details(self):
        print(f"The Title is : {self.title}")
        print(f"The author is : {self.author}")
        print(f"The isbn is : {self.isbn}")
        print(f"The total copies :{self.total_copies}\n")
book1=Book("The Universe","Nicole",12345,42)
book2=Book("Animal Kingdom","Leelavathy",67890,29)
book3=Book("Planets","Ramani",45362,37)


class Member:
    def __init__(self,name,member_id,borrowed_books):
        self.name=name
        self.member_id=member_id
        self.borrowed_books=borrowed_books
        
    def member_details(self):
        print(f"Member Name: {self.name}")
        print(f"Member Id: {self.member_id}")
        print(f"Borrowed books :{self.borrowed_books}")
member1= Member("Giruja",12,["Animal Kingdom","Planets"])
member2=Member("Vihaan",30,["The Universe","Animal Kingdom"])


"""title=input("Enter the title of the book:")
author=input("Enter the author of the book:")
isbn=int(input("Enter the isbn:"))
total_copies=int(input("Enter the total no of copies:"))"""

class Library:
    def __init__(self):
        self.books=[]
        self.members=[]
    
    def add_book(self,book):
        self.books.append(book)
        
    def show_book(self):
        for i in self.books:
            i.book_details()
    def add_member(self,member):
        self.members.append(member)
    def show_member(self):
        for i in self.members:
           i.member_details()
    def remove_book(self,title):
        for i in self.books:
            if title.lower()==i.title.lower():
                self.books.remove(i)
                print("Book Removed")
                return
        print("Book Not Found")
    def issue_book(self,member_name,book_name):
        for book in self.books:
            if book_name.lower() == book.title.lower():
                if book.total_copies>0:
                  for member in self.members:
                    borrowed=[b.lower() for b in member.borrowed_books]
                    if member_name.lower()==member.name.lower() and book_name.lower() not in borrowed:
                        member.borrowed_books.append(book_name)
                        book.total_copies=book.total_copies-1
                        print("Book Issued")
                        return
                    elif member_name.lower()==member.name.lower() and book_name.lower() in borrowed:
                        print(f"{member_name} already borrowed {book_name}")
                        return
                  print("Member Not Found")
                  return
                elif book.total_copies==0:
                      print("Book is not available")
                      return          
        print("Book Not Found")
    def return_book(self,book_name,member_name):
        for member in self.members:
            borrowed=[b.lower() for b in member.borrowed_books]
            if member_name.lower()==member.name.lower() and book_name.lower() in borrowed:
                       for b in member.borrowed_books:
                           if b.lower()==book_name.lower():
                             member.borrowed_books.remove(b)
                             print("Book Returned")
                             break
                       for book in self.books:
                           if book_name.lower()==book.title.lower():
                              book.total_copies=book.total_copies+1
                       return
            elif member_name.lower()==member.name.lower() and book_name.lower() not in borrowed:
                        print(f"{member.name} has not borrowed {book_name}.")
                       
    def borrowed_books(self,member_name):
        for member in self.members:
            if member_name.lower()==member.name.lower():
                print(f"Borrowed_Books:{member.borrowed_books}")
                return True
        print("Member not found")
        return False
    def search_book(self,book_name):
        for book in self.books:
            if book.title.lower()==book_name.lower():
                book.book_details()
                    
                        
obj=Library()
obj.add_book(book1)
obj.add_book(book2)
obj.add_book(book3)

obj.add_member(member1)
obj.add_member(member2)
print("Library Management System")
while True:
    
    print("1.Show Books")
    print("2.Show Members")
    print("3.Add Books")
    print("4.Add Members")
    print("5.Remove Books")
    print("6.Issue Book")
    print("7.Return Book")
    print("8.Search Book")
    print("9.Exit")
    try:
        ch=int(input("Enter your choice:"))
        if ch==9:
            print("Thank you")
            break
        elif ch==1:
            obj.show_book()
        elif ch==2:
            obj.show_member()
        elif ch==3:
            title=input("Enter the name of the book:")
            author=input("Enter the author of the book:")
            isbn=int(input("Enter the isbn:"))
            total_copies=int(input("Enter the total copies:"))
            obj.add_book(Book(title,author,isbn,total_copies))
        elif ch==4:
            name=input("Enter the name of the member:")
            member_id=int(input("Enter the id of the member:"))
            obj.add_member(Member(name,member_id,[]))
        elif ch==5:
            book_name=input("Enter the book to be removed:")
            obj.remove_book(book_name)
        elif ch==6:
            book_name=input("Enter the book name:")
            member_name=input("Enter the member name:")
            obj.issue_book(member_name,book_name)
        elif ch==7:
            member_name=input("Enter the member name:")
            if obj.borrowed_books(member_name)== True:
               book_name=input("Enter the book name to be returned:")
               obj.return_book(book_name,member_name)
        elif ch==8:
            book_name=input("Enter the book name:")
            obj.search_book(book_name)
            
                
    except ValueError:
        print("Please enter only numbers")

               
        
        
 
