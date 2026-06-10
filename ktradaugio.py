inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def show_inventory(inventory_list):

    if not inventory_list:
        print("Kho hàng hiện đang trống!")
        return

    print("-" * 40)
    print(f"{'ID':<10} | {'Tên hàng hóa':<15} | {'Số lượng':<10}")
    print("-" * 40)
    
    for item in inventory_list:
        print(f"{item['id']:<10} | {item['name']:<15} | {item['quantity']:<10}")
    
    print("-" * 40)

def add_item(inventory_list):
    while True:
        item_id = input("Nhập ID hàng hóa: ").strip()
        if item_id:
            break
        print("ID không được để trống. Vui lòng nhập lại.")

    while True:
        item_name = input("Nhập Tên hàng hóa: ").strip()
        if item_name:
            break
        print("Tên hàng hóa không được để trống")

    while True:
        try:
            item_qty_input = input("Nhập Số lượng: ").strip()
            item_qty = int(item_qty_input)
            if item_qty > 0:
                break
            print("Số lượng phải là số nguyên lớn hơn 0")
        except ValueError:
            print("Số lượng phải là số nguyên. Vui lòng nhập lại")

    new_item = {
        'id': item_id,
        'name': item_name,
        'quantity': item_qty
    }
    
    inventory_list.append(new_item)
    print("Thêm hàng hóa vào kho thành công!")

def update_quantity(inventory_list):
    search_id = input("Nhập ID hàng hóa cần cập nhật: ").strip()
    
    found = False
    for item in inventory_list:
        if item['id'] == search_id:
            found = True
            while True:
                try:
                    new_qty_input = input(f"Nhập số lượng mới cho {item['name']}: ").strip()
                    new_qty = int(new_qty_input)
                    if new_qty > 0:
                        item['quantity'] = new_qty
                        print("Cập nhật số lượng thành công!")
                        break
                    else:
                        print("Số lượng phải lớn hơn 0.")
                except ValueError:
                    print("Vui lòng nhập số nguyên.")
            break
    
    if not found:
        print(f"Không thấy hàng hóa có mã [{search_id}]!")

def main():

    while True:
        print("1. Xem danh sách hàng tồn kho")
        print("2. Nhập thêm hàng hóa mới")
        print("3. Cập nhật số lượng tồn kho")
        print("4. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case '1':
                show_inventory(inventory)
            case '2':
                add_item(inventory)
            case '3':
                update_quantity(inventory)
            case '4':
                print("Cảm ơn bạn đã sử dụng phân mềm!")
                break
            case _:
                print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()