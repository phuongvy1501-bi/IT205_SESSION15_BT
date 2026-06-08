def menu():
    print("""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
          """);


inventory_stock = 100
total_revenue = 0.0

def input_int(msg_input ,msg_err:str = "Vui lòng nhập 1 số lớn hơn 0"):
    while True:
        try:
            value = int(input(f"{msg_input}"));
            if value <= 0:
                print(f"Số nhập vào phải > 0");
                continue;2
        except ValueError:
            print(f"{msg_err}");
        else:
            return value;

def add_stock(amount):
    global inventory_stock
    inventory_stock = inventory_stock + amount;
    print(f"Đã nhập thành công {amount} sản phẩm");
    print(f"Tồn kho hiện tại: {inventory_stock}");



def main():
    while True:
        menu();
        choice = input("Chọn chức năng: ");
        match choice:
            case "4":
                print("Thoát chương trình!");
            case "1":
                amount = input_int("Nhập số lượng sản phẩm muốn thêm: ");
                add_stock(amount);
            case "2":
                quantity = input_int("nhập số lượng sản phẩm muốn mua: ");



if __name__ == "__main__":
    main();