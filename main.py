# main.py
import product_manager as pm

def menu():
    print("\n===== QUẢN LÝ SẢN PHẨM =====")
    print("1. Thêm sản phẩm")
    print("2. Hiển thị sản phẩm")
    print("3. Xóa sản phẩm")
    print("0. Thoát")

while True:
    menu()
    choice = input("Chọn chức năng: ")
    if choice == "1":
        pm.add_product()
    elif choice == "2":
        pm.show_products()
    elif choice == "3":
        pm.delete_product()
    elif choice == "0":
        print(" Thoát chương trình")
        break
    else:
        print(" Lựa chọn không hợp lệ")
