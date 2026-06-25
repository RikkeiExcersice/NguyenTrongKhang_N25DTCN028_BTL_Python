class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_book(self, book):
        self.books.append(book)

    def view_books(self):
        if not self.books:
            print("Danh sách sách trống!")
            return

        for book in self.books:
            book.show_info()

    def search_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def delete_book(self, book_id):
        book = self.search_book(book_id)

        if book:
            self.books.remove(book)
            print("Xóa sách thành công!")
        else:
            print("Không tìm thấy sách!")

    def add_student(self, student):
        self.students.append(student)

    def view_students(self):
        if not self.students:
            print("Danh sách sinh viên trống!")
            return

        for student in self.students:
            student.show_info()

    def search_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def delete_student(self, student_id):
        student = self.search_student(student_id)

        if student:
            self.students.remove(student)
            print("Xóa sinh viên thành công!")
        else:
            print("Không tìm thấy sinh viên!")

    def borrow_book(self, student_id, book_id):
        student = self.search_student(student_id)

        if not student:
            print("Không tìm thấy sinh viên!")
            return

        book = self.search_book(book_id)

        if not book:
            print("Không tìm thấy sách!")
            return

        if book.borrow_book():
            print("Mượn sách thành công!")
        else:
            print("Sách đã hết!")

    def return_book(self, book_id):
        book = self.search_book(book_id)

        if not book:
            print("Không tìm thấy sách!")
            return

        book.return_book()
        print("Trả sách thành công!")