"""
Smart ATM Machine System
Author: Student
Description: Hệ thống quản lý giao dịch ATM sử dụng Hàm trong Python.
"""

# ================= Global Variables =================
atm_vault_balance = 50000000      # 50 triệu VND trong cột tiền ATM
user_account_balance = 10000000   # 10 triệu VND trong tài khoản người dùng


# ================= Core Functions =================

def display_balances() -> None:
    """Hiển thị số dư tài khoản của người dùng và số dư tiền mặt trong ATM (Debug)."""
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount: int) -> bool:
    """Nạp tiền vào tài khoản người dùng và cập nhật quỹ ATM.

    Args:
        amount (int): Số tiền muốn nạp (phải lớn hơn 0).

    Returns:
        bool: True nếu nạp tiền thành công.
    """
    global user_account_balance, atm_vault_balance
    
    user_account_balance += amount
    atm_vault_balance += amount
    return True


def check_withdrawal_rules(amount: int) -> str:
    """Kiểm tra các điều kiện rút tiền (Hạn mức tài khoản, quỹ ATM).

    Args:
        amount (int): Số tiền khách hàng muốn rút.

    Returns:
        str: Trạng thái kiểm tra ("INSUFFICIENT_FUNDS", "ATM_OUT_OF_CASH", hoặc "OK").
    """
    # Biến cục bộ (Local variables) phục vụ tính toán chi phí
    fee = 1100
    total_deduction = amount + fee

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    
    return "OK"


def execute_withdrawal(total_deduction: int, amount_to_dispense: int) -> None:
    """Thực hiện trừ tiền trên hệ thống và in biên lai giao dịch thành công.

    Args:
        total_deduction (int): Tổng số tiền bị trừ ở tài khoản (gồm cả phí).
        amount_to_dispense (int): Số tiền mặt máy ATM nhả ra cho khách.
    """
    global user_account_balance, atm_vault_balance
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    
    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


# ================= Main Program Loop =================

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        choice = input("Vui lòng chọn giao dịch (1-4): ").strip()

        if choice == "1":
            display_balances()

        elif choice == "2":
            print("\n--- NẠP TIỀN ---")
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
                # Bẫy 2: Nhập số âm hoặc bằng 0
                if amount <= 0:
                    print("Số tiền không hợp lệ")
                    continue
                
                if deposit_money(amount):
                    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
            except ValueError:
                print("Lỗi: Vui lòng nhập số nguyên hợp lệ.")

        elif choice == "3":
            print("\n--- RÚT TIỀN ---")
            try:
                amount = int(input("Nhập số tiền cần rút: "))
                # Bẫy 2: Nhập số âm hoặc bằng 0
                if amount <= 0:
                    print("Số tiền không hợp lệ")
                    continue
                
                # Bẫy 1: Số tiền phải là bội số của 50,000
                if amount % 5000 != 0: # Đề bài ghi 50,000 nhưng phần text là 50.000, kiểm tra chia hết cho 50000
                    print("Số tiền rút phải là bội số của 50,000")
                    continue

                # Kiểm tra các quy tắc rút tiền
                status = check_withdrawal_rules(amount)
                
                if status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản của bạn không đủ.")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif status == "OK":
                    fee = 1100
                    total_deduction = amount + fee
                    execute_withdrawal(total_deduction, amount)
            except ValueError:
                print("Lỗi: Vui lòng nhập số nguyên hợp lệ.")

        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()