name = input('Nhập họ và tên bệnh nhân: ')
age = int(input('Nhập tuổi bệnh nhân: '))

if name.strip() == '' or age < 0 or age > 150:
    print('LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!"')
else : 
    if age < 6:
        print('ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.')
    elif age > 80:
        print('ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.')
    else:
        print('KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.')

print('--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---')
print('Họ và tên bệnh nhân: ',name)
print('Tuổi bệnh nhân: ',age)
print('Kết quả: ', 'LỖI' if name.strip() == '' or age < 0 or age > 150 else 'HỢP LỆ')

#(1) Phân tích lỗi
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào và định dạng đầu ra.
# input : họ và tên bệnh nhân dùng string, tuổi dùng int
# output : in ra phiếu khám bệnh với tên và tuổi của bệnh nhân

# Đề xuất giải pháp: Sử dụng cấu trúc điều kiện (if-elif-else), điều kiện lồng nhau hoặc toán tử logic để vừa kiểm tra lỗi vừa phân luồng.
# kiểm tra tuổi nếu âm hoặc lớn hơn 150 thì in ra lỗi, nếu < 6 tuổi thì phân thành bệnh nhi,
# nếu > 80 thì thành người cao tuổi còn lại là người lớn

# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả lưu đồ luồng chương trình (kiểm tra lỗi → phân luồng → in phiếu).
# nhập tên và tuổi
# nếu tuổi < 0 hoặc > 150 thì in ra lỗi
# nếu tuổi < 6 thì in ra phiếu khám bệnh cho bệnh nhi
# nếu tuổi > 80 thì in ra phiếu khám bệnh cho người cao tuổi
# còn lại in ra phiếu khám bệnh cho người lớn

