class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.points = points
    @property
    def points(self):
        return self.__points
    @points.setter
    def points(self, value):
        if not isinstance(value, int):
            raise ValueError("Điểm tích lũy phải là số nguyên!")
        if value < 0:
            raise ValueError("Điểm tích lũy không được âm!")
        self.__points = value
    def add_points(self, amount):
        if not isinstance(amount, int):
            raise ValueError("Số điểm cộng thêm phải là số nguyên!")
        if amount < 0:
            raise ValueError("Số điểm cộng thêm không được âm!")
        self.__points += amount
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

try:
    card1 = MemberCard("Le Van C", 100)
    card1.add_points(50)
    result = MemberCard.is_eligible_for_voucher(250000)
    print(f"Khách hàng: {card1.customer_name}")
    print(f"Điểm hiện tại: {card1.points}")
    print(f"Hóa đơn 250k có được tặng Voucher không? {result}")
except ValueError as e:
    print("Lỗi:", e)


"""
1. Thiếu Data Validation:
- Thuộc tính points được khai báo public nên có thể bị gán giá trị âm
  hoặc chuỗi, làm mất tính toàn vẹn dữ liệu
- Khắc phục bằng cách đóng gói dữ liệu với __points kết hợp
  @property và @setter để kiểm tra dữ liệu trước khi cập nhật

2. Dùng sai loại Method:
- is_eligible_for_voucher() không sử dụng thuộc tính của đối tượng
  nhưng lại được khai báo là Instance Method.
- Khắc phục bằng @staticmethod để có thể gọi trực tiếp từ Class
"""