from book import Book
from student import Student
from library import Library

library = Library()

while True:

    print("\n========== QUẢN LÝ THƯ VIỆN ==========")
    print("1. Thêm sách")
    print("2. Hiển thị danh sách sách")
    print("3. Tìm kiếm sách")
    print("4. Xóa sách")
    print("5. Thêm sinh viên")
    print("6. Hiển thị danh sách sinh viên")
    print("7. Tìm kiếm sinh viên")
    print("8. Xóa sinh viên")
    print("9. Mượn sách")
    print("10. Trả sách")
    print("0. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":
            try:
                book_id = input("Nhập mã sách: ")
                title = input("Nhập tên sách: ")
                author = input("Nhập tác giả: ")

                quantity = int(input("Nhập số lượng: "))

                if quantity < 0:
                    raise ValueError

                book = Book(
                    book_id,
                    title,
                    author,
                    quantity
                )

                library.add_book(book)

                print("Thêm sách thành công!")

            except ValueError:
                print("Số lượng phải là số nguyên không âm!")

        case "2":
            library.view_books()

        case "3":
            book_id = input("Nhập mã sách cần tìm: ")

            book = library.search_book(book_id)

            if book:
                print("Đã tìm thấy sách:")
                book.show_info()
            else:
                print("Không tìm thấy sách!")

        case "4":
            book_id = input("Nhập mã sách cần xóa: ")
            library.delete_book(book_id)

        case "5":
            student_id = input("Nhập mã sinh viên: ")
            full_name = input("Nhập họ tên: ")
            class_name = input("Nhập lớp: ")

            student = Student(
                student_id,
                full_name,
                class_name
            )

            library.add_student(student)

            print("Thêm sinh viên thành công!")

        case "6":
            library.view_students()

        case "7":
            student_id = input("Nhập mã sinh viên cần tìm: ")

            student = library.search_student(student_id)

            if student:
                print("Đã tìm thấy sinh viên:")
                student.show_info()
            else:
                print("Không tìm thấy sinh viên!")

        case "8":
            student_id = input("Nhập mã sinh viên cần xóa: ")
            library.delete_student(student_id)

        case "9":
            student_id = input("Nhập mã sinh viên: ")
            book_id = input("Nhập mã sách: ")

            library.borrow_book(
                student_id,
                book_id
            )

        case "10":
            book_id = input("Nhập mã sách: ")
            library.return_book(book_id)

        case "0":
            print("Đã thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")