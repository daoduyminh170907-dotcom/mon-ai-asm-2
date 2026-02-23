product= []
def add_product():
    ma_san_pham=input("Nhập mã sản phẩm:")
    thuong_hieu=input("Nhập thương hiệu:")
    gia=int(input("Nhập giá tiền:"))
    so_luong=int(input("Nhập số lượng còn:"))
    sp = {
        "ma": ma_san_pham,
        "thuong_hieu": thuong_hieu,
        "gia": gia,
        "ton_kho": so_luong,
    }
    product.append(sp)
    print("Đã thêm sản phẩm ")