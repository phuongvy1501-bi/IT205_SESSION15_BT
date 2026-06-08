"""
TechStore Inventory Management System
Author: Student
Description: Quản lý kho hàng và doanh thu sử dụng Hàm trong Python.
"""

# ================= Global Variables =================
inventory_stock = 100
total_revenue = 0.0


# ================= Core Functions =================

def add_stock(amount: int) -> None:
    """Thêm số lượng hàng vào kho.

    Args:
        amount (int): Số lượng sản phẩm muốn nhập thêm (phải lớn hơn 0).
    """
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity: int) -> bool:
    """Kiểm tra xem số lượng hàng trong kho có đủ để bán hay không.

    Args:
        quantity (int): Số lượng sản phẩm khách muốn mua.

    Returns:
        bool: True nếu đủ hàng, False nếu không đủ hàng.
    """
    global inventory_stock
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True


def calculate_final_price(quantity: int, price: float) -> float:
    """Tính toán chi tiết hóa đơn, áp dụng giảm giá và thuế VAT.

    Args:
        quantity (int): Số lượng mua.
        price (float): Đơn giá của một sản phẩm.

    Returns:
        float: Tổng số tiền cuối cùng khách phải thanh toán.
    """
    # Biến cục bộ (Local variables) phục vụ tính toán
    subtotal = quantity * price
    discount = 0.0

    # Áp dụng giảm giá 10% nếu tổng tiền tạm tính >= 1000
    if subtotal >= 1000:
        discount = subtotal * 0.10

    # Tính thuế VAT 8% dựa trên tổng tiền sau khi giảm giá
    tax = (subtotal - discount) * 0.08
    final_total = subtotal - discount + tax

    # In hóa đơn chi tiết
    print("-> Hóa đơn chi tiết:")
    print(f"   Số lượng: {quantity} | Đơn giá: ${price:.1f}")
    print(f"   Tạm tính: ${subtotal:.1f}")
    print(f"   Giảm giá (10%): ${discount:.1f}")
    print(f"   Thuế VAT (8%): ${tax:.1f}")
    print(f"   Tổng thanh toán: ${final_total:.1f}")

    return final_total


def print_report() -> None:
    """In báo cáo tổng quan về tình hình kinh doanh của cửa hàng.

    Hàm này truy cập vào hai biến toàn cục `inventory_stock` và `total_revenue`
    để hiển thị lượng tồn kho hiện tại và tổng doanh thu đã tích lũy.
    """
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")


# ================= Main Program Loop =================

def main():
    global inventory_stock, total_revenue

    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("\n--- NHẬP HÀNG ---")
            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                add_stock(amount)
            except ValueError:
                print("Lỗi: Vui lòng nhập vào một số nguyên hợp lệ.")

        elif choice == "2":
            print("\n--- BÁN HÀNG ---")
            try:
                quantity = int(input("Nhập số lượng mua: "))
                if quantity <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                # Bước 1: Kiểm tra kho hàng trước
                if not process_sale(quantity):
                    continue  # Quay lại menu chính nếu không đủ hàng

                price = float(input("Nhập đơn giá ($): "))
                if price <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                # Bước 2: Tính toán tiền và in hóa đơn
                final_price = calculate_final_price(quantity, price)

                # Bước 3: Hoàn tất giao dịch (Cập nhật biến toàn cục)
                inventory_stock -= quantity
                total_revenue += final_price
                print("Đã bán thành công!")

            except ValueError:
                print("Lỗi: Vui lòng nhập đúng kiểu dữ liệu số.")

        elif choice == "3":
            print()
            print_report()

        elif choice == "4":
            print("Cảm ơn đại ka đã sử dụng phần mềm. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()