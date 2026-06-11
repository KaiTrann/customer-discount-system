# Tổng tiền tối thiểu để khách hàng được giảm giá
MIN_TOTAL_FOR_DISCOUNT = 50_000_000

# Tỷ lệ giảm giá cho khách hàng thân thiết là 10%
DISCOUNT_RATE = 0.1


# Hàm tính tỷ lệ giảm giá
# previous_total: tổng giá trị mua hàng trước đó trong năm
# current_order: giá trị đơn hàng hiện tại
def calculate_discount(previous_total, current_order=0):

    # Kiểm tra điều kiện tổng tiền mua hàng để được giảm giá
    if previous_total >= MIN_TOTAL_FOR_DISCOUNT:

        # Nếu thỏa mãn điều kiện thì trả về tỷ lệ giảm giá 10%
        return DISCOUNT_RATE

    # Nếu chưa thỏa mãn điều kiện thì không được giảm giá
    return 0