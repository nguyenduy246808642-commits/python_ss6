price = float(input("Nhập đơn giá sản phẩm: "))
quantity = int(input("Số lượng mua: "))
total_price = price * quantity

if total_price >= 1000000:
    total_price *= 0.9
print(f"Tổng số tiền cần phải thanh toán là: {total_price}")
