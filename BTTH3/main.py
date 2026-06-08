"""
SkyBooking System - Flight VN2026
Author: Student
Description: Hệ thống cốt lõi quản lý đặt vé và doanh thu chuyến bay sử dụng hàm.
"""

# ================= Global Variables & Constants =================
available_seats = 50       # Số lượng ghế trống ban đầu (Sức chứa tối đa: 50)
flight_revenue = 0.0       # Tổng doanh thu ban đầu
BASE_PRICE = 2000.0        # Giá vé cơ bản (Hằng số)


# ================= Core Functions =================

def calculate_ticket_cost(quantity: int, ticket_class: int) -> float:
    """Tính toán chi tiết chi phí đặt vé bao gồm phụ thu hạng vé và phí dịch vụ.

    Args:
        quantity (int): Số lượng vé muốn đặt.
        ticket_class (int): Hạng vé đặt (1: Economy, 2: Business).

    Returns:
        float: Tổng số tiền cuối cùng sau khi cộng 5% phí dịch vụ sân bay.
    """
    # Xác định giá vé theo hạng ghế
    if ticket_class == 1:
        ticket_price = BASE_PRICE
        class_name = "Economy"
    else:
        ticket_price = BASE_PRICE * 1.5
        class_name = "Business"

    # Tính toán các chi phí (Local variables)
    subtotal = quantity * ticket_price
    service_fee = subtotal * 0.05
    final_total = subtotal + service_fee

    # In hóa đơn chi tiết ra màn hình
    print("-> Xác nhận đặt chỗ:")
    print(f"   Số lượng: {quantity} | Hạng: {class_name}")
    print(f"   Tạm tính: ${subtotal:.1f}")
    print(f"   Phí dịch vụ (5%): ${service_fee:.1f}")
    print(f"   Tổng thanh toán: ${final_total:.1f}")

    return final_total


def process_booking(quantity: int, total_cost: float) -> None:
    """Xử lý trừ ghế và cộng doanh thu toàn cục nếu thỏa mãn điều kiện kho ghế.

    Args:
        quantity (int): Số lượng vé khách đặt.
        total_cost (float): Tổng số tiền thanh toán nhận từ hàm tính toán chi phí.
    """
    global available_seats, flight_revenue

    # Bẫy 1 — Overbooking: Kiểm tra số lượng ghế trống
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return

    # Cập nhật trạng thái hệ thống toàn cục
    available_seats -= quantity
    flight_revenue += total_cost
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")


def process_refund(quantity: int) -> float:
    """Xử lý hoàn vé theo chính sách hoàn 80% giá cơ bản và cập nhật hệ thống.

    Args:
        quantity (int): Số lượng vé muốn hủy.

    Returns:
        float: Số tiền hệ thống hoàn trả lại cho khách hàng.
    """
    global available_seats, flight_revenue

    # Bẫy 2 — Hủy khống vé (Ghost Refund): Tổng ghế sau hủy không được > 50
    if available_seats + quantity > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0.0

    # Tính tiền hoàn trả (Chỉ 80% giá cơ bản, không hoàn phí dịch vụ)
    refund_amount = quantity * (BASE_PRICE * 0.8)

    # Cập nhật biến toàn cục
    available_seats += quantity
    flight_revenue -= refund_amount

    return refund_amount


def print_flight_report() -> None:
    """In ra tình trạng và báo cáo tài chính hiện tại của chuyến bay VN2026.

    Định dạng báo cáo hiển thị:
    - Sức chứa tối đa cố định (50)
    - Số ghế đã bán (Tính toán bằng: 50 - ghế trống hiện tại)
    - Số ghế trống còn lại
    - Tổng doanh thu thực tế lũy kế
    """
    booked_seats = 50 - available_seats
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")


# ================= Main Loop Function =================

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")
            try:
                quantity = int(input("Nhập số lượng vé: "))
                # Bẫy 3 — Dữ liệu rác: Số âm hoặc bằng 0
                if quantity <= 0:
                    print("Lỗi: Số lượng vé phải lớn hơn 0.")
                    continue

                ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                # Bẫy 3 — Nhập sai hạng vé
                if ticket_class not in [1, 2]:
                    print("Lỗi: Hạng vé không hợp lệ! Vui lòng chỉ chọn 1 hoặc 2.")
                    continue

                # Thực hiện quy trình phối hợp 2 hàm chuyên biệt theo thiết kế
                total_cost = calculate_ticket_cost(quantity, ticket_class)
                process_booking(quantity, total_cost)

            except ValueError:
                print("Lỗi: Vui lòng nhập đúng định dạng số nguyên.")

        elif choice == "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")
            try:
                quantity = int(input("Nhập số lượng vé muốn hủy: "))
                # Bẫy 3 — Dữ liệu rác: Số âm hoặc bằng 0
                if quantity <= 0:
                    print("Lỗi: Số lượng vé hủy phải lớn hơn 0.")
                    continue

                refund_cash = process_refund(quantity)
                
                # Nếu tiền hoàn > 0 nghĩa là không dính bẫy Ghost Refund
                if refund_cash > 0.0:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_cash:.1f} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")

            except ValueError:
                print("Lỗi: Vui lòng nhập đúng định dạng số nguyên.")

        elif choice == "3":
            print()
            print_flight_report()

        elif choice == "4":
            print("Đang đóng hệ thống... Phiên làm việc đã kết thúc. Tạm biệt đại ka!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 4.")


if __name__ == "__main__":
    main()