# Lỗi:
#   - "express_orders.insert(0, "GE100-FAST")" sau khi chạy dòng lệnh 
#   này khiến chỉ số của các đơn hàng trước đó bị thay đổi, chỉ số tăng 
#   thêm 1.
#   - Chính vì bị thay đổi chỉ số "express_orders[1] = "GE102-UPDATED"
#   khiến việc cập nhật đơn hàng đã bị sai, cập nhật sai theo chỉ số ban đầu
#   - "GE100-FAST" vào đầu danh sách thì "GE102-WRONG" bị đẩy xuống chỉ số thứ 2
#   - Nếu muốn xóa đơn hàng "GE103-CANCEL" bằng remove ta sẽ truyền mã đơn
#   hàng vào remove và xóa, sẽ tránh trường hợp xóa nhầm chỉ số
#   - Câu lệnh "current_order = express_orders.pop()" này sai vì khi pop() 
#   không truyền gì vào sẽ xóa phần tử nằm cuối danh sách
#   -> SỬA

# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)