inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]


def show_inventory(inventory_list):

    if not inventory_list:
        print("Kho hàng hiện đang trống!")
        return

    print("-" * 40)
    print(f"{'ID':<10} {'Tên hàng hóa':<15} {'Số lượng':<10}")
    print("-" * 40)
    
    for item in inventory_list:
        print(f"{item['id']:<10} {item['name']:<15} {item['quantity']:<10}")
    
    print("-" * 40)
    
    
show_inventory(inventory)