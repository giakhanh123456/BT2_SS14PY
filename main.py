# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    new_total = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")

    return new_total

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", add_reward_points(50))