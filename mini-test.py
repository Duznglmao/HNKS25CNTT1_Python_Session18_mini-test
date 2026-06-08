LINE = "=" * 50
THIN_LINE = "-" * 40
 
products_list = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]

def show_menu() -> None:
    print(
f"""
{LINE}  
    QUẢN LÝ CỬA HÀNG - MINI STORE
{LINE}
1. Xem danh sách sản phẩm hiện có
2. Thêm mới một sản phẩm
3. Cập nhật giá sản phẩm theo ID
4. Thoát chương trình
{LINE}
""")
    
def legit_price(price: str) -> int | None:
    if not price.isdigit():
        print("Giá phải bán là chữ số!")
        return None
    else:
        price = int(price)
        if price <= 0:  
            print("Giá bán phải lớn hơn 0!")
            return None
        else:
            return price
    
def show_products(prod_list: list) -> None:
    if not prod_list:
        print("Cửa hàng hiện chưa có sản phẩm nào!")
        return

    print("---- DANH SÁCH SẢN PHẨM ----")
    print(f"{'ID':<10} | {'Tên sản phẩm':<20} | {'Giá bán':<10}")
    print(f"{THIN_LINE}")
    for product in prod_list:
        print(f"{product['id']:<10} | {product['name']:<20} | {product['price']:<10}")  
    print(f"{THIN_LINE}")
        
def add_product(prod_list: list) -> None:
    try:
        while True:
            while True:
                new_id = input("Mời nhập vào id: ").strip()
                
                if not new_id:
                    print("Mã sản phẩm không được để trống!")
                    continue
                
                if any(product["id"] == new_id for product in prod_list):
                    print("Mã sản phẩm bị trùng!")
                    continue
                
                break
                
            while True:
                new_name = input("Mời nhập vào tên: ").strip()
                if not new_name:
                    print("Tên sản phẩm không được để trống!")
                    continue
                break
            
            while True:
                new_price_input = input("Mời nhập vào giá: ").strip()
                new_price = legit_price(new_price_input)
                
                if new_price is None:
                    continue
                break
            
            new_product = {
                "id": new_id,
                "name": new_name,
                "price": new_price
            }
            
            prod_list.append(new_product)
            print("Thêm sản phẩm thành công!")            
            break
    except ValueError as e:
        print(f"{e}") 
        
def update_price(prod_list: list) -> None:
    try:
        update_id = input("Mời nhập vào mã sản phẩm: ").strip()
        
        product = next((product for product in prod_list if product["id"] == update_id), None)
        
        if product is None:
            print(f"Không tìm thấy sản phẩm có mã [{update_id}]!")
        else:
            while True:
                price_update = legit_price(input("Mời nhập vào giá bán mới: ").strip())
                
                if price_update is not None:
                    product["price"] = price_update
                    print("Cập nhật giá thành công!")
                    break
    except ValueError as e: 
        print(f"{e}")
    
def main() -> None:
    while True:
        show_menu()
        
        user_choice_input = input("Mời nhập vào lựa chọn của bạn: ").strip()
        if not user_choice_input.isdigit():
            print("Lựa chọn của bạn không hợp lệ!")
            continue
        
        user_choice = int(user_choice_input)
        if user_choice not in (1, 2, 3, 4):
            print("Vui lòng chọn từ 1 đến 4!")
            continue
        
        match user_choice:
            case 1:
                show_products(products_list)
                
            case 2:
                add_product(products_list)
                
            case 3:
                update_price(products_list)
                
            case 4:
                print("Cảm ơn bạn đã sử dụng phần mềm!")
                print("[Chương trình kết thúc]")
                break
            
if __name__ == "__main__":
    main()