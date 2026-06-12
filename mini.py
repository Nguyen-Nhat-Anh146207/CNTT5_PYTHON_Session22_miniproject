import logging

logging.basicConfig(
    filename="product_manager.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

product_db = [{
        "product_id": "P01",
        "product_name": "Coca Cola",
        "price": 15000,
        "quantity": 15
    },
    {
        "product_id": "P02",
        "product_name": "Pepsi",
        "price":12000,
        "quantity": 20
    },
{
        "product_id": "P03",
        "product_name": "Sprite",
        "price": 20000,
        "quantity": 18
    }]

def display_products(products):
    if len(products) ==0:
        print("Danh sách rỗng")
        return 
    else:
        print("STT| ID    | TÊN SẢN PHẨM | GIÁ | SỐ LƯỢNG")  
        print("-------------------------------------------")
        for i,products in enumerate(product_db, start=1):
            print(f"{i}| {products["product_id"]} | {products["product_name"]} | {products["price"]} | {products["quantity"]}")
        
def add_product(products):
    while True:
        new_id = input("Nhập mã sản phẩm:").strip().upper()
        if new_id == "":
            print("Mã không được rỗng")
            continue
        for products in product_db:
            if products["product_id"] == new_id:
                logging.warning(f" Duplicate product ID {new_id}")
                print("Mã không được trùng")
                continue
        new_name = input("Nhập tên sản phẩm:").strip()
        if new_name =="":
            print("Tên không để trống")
            continue
        while True:
            try:
                new_price = input("Nhập giá sản phẩm:")
                if float(new_price) > 0:
                    print("Giá phải lớn hơn 0")
                    break
                if new_price.isdigit():
                    print("Giá phải là số")
            except ValueError:
                logging.warning(" Invalid price input")
                print("Giá là chữ")
                break
        while True:
            try:
                new_quantity= input("Nhập giá sản phẩm:")
                if int(new_quantity) > 0:
                    print("Số lượng phải lớn hơn 0")
                    continue
            except ValueError:
                logging.warning(" Invalid price input")
                print("Vui lòng nhập lại")
                break
            
        new_product = {
            "product_id": new_id,
            "product_name": new_name,
            "price": float(new_price),
            "quantity": new_quantity
        }
        product_db.append(new_product)
        print("Thêm thành công")
        logging.info("Added new product")

def update_product(products):
    new_id = input("Nhập mã sản phẩm:").strip()
    for products in product_db:
            if products["product_id"] == new_id:
                print("Mã không được trùng")
                continue
    new_name = input("Nhập tên sản phẩm:").strip()
    if new_name =="":
        print("Tên không để trống")
    while True:
        try:
            new_price = input("Nhập giá sản phẩm:")
            if float(new_price) > 0:
                print("Giá phải lớn hơn 0")
                break
            if new_price.isdigit():
                print("Giá phải là số")
        except ValueError:
            logging.warning(" Invalid price input")
            print("Giá là chữ")
            break
    while True:
        try:
            new_quantity= input("Nhập giá sản phẩm:")
            if int(new_quantity) > 0:
                print("Số lượng phải lớn hơn 0")
                continue
        except ValueError:
            logging.warning(" Invalid price input")
            print("Vui lòng nhập lại")
            break
            
        
        
if __name__ == "__main__":
    while True:
        choice = int(input("""
    ===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====

    1. Hiển thị danh sách sản phẩm
    2. Thêm sản phẩm
    3. Cập nhật sản phẩm
    4. Thoát

    ==============================
    Chọn chức năng:
    """))
        match choice:
            case 1:
                display_products(product_db)
            case 2:
                add_product(product_db)
            case 3:
                update_product(product_db)
            case 4:
                logging.info("System closed.")
                print("Cảm ơn bạn đã sử dụng chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")
            
    