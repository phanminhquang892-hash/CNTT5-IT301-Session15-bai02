"""Thứ tự lấy hàng cho kho Lazada theo mức ưu tiên và giờ đặt."""

LABELS = ["Hỏa tốc", "Nhanh", "Tiêu chuẩn"]


def priority_rank(label):
    """Hạng của mức ưu tiên (0 = Hỏa tốc, 1 = Nhanh, 2 = Tiêu chuẩn), không phân biệt hoa thường và khoảng trắng; sai thì -1."""
    for i in range(len(LABELS)):
        if label.strip().lower() == LABELS[i].lower():
            return i
    return -1


def time_to_minutes(text):
    """Đổi "HH:MM" (00:00 đến 23:59) ra số phút từ 0 giờ; sai dạng thì -1."""
    if len(text) != 5 or text[2] != ':' or not all(c in '0123456789' for c in text[:2]+text[3:]):
        return -1
    h, m = int(text[:2]), int(text[3:])
    if h > 23 or m > 59:
        return -1
    return h * 60 + m


def dispatch_order(orders):
    """Các dòng thứ tự lấy hàng: đơn hợp lệ đã xếp, rồi các dòng "Bỏ qua ..." theo thứ tự nhận."""
    if not orders:
        return ["Không có đơn"]
    valid, errors = [], []
    for code, label, text in orders:
        rank = priority_rank(label)
        if rank == -1:
            errors.append(f"Bỏ qua {code}: mức ưu tiên '{label}' không hợp lệ")
            continue
        minutes = time_to_minutes(text)
        if minutes == -1:
            errors.append(f"Bỏ qua {code}: giờ '{text}' không hợp lệ")
            continue
        valid.append(((rank, minutes, code), f"{code} | {LABELS[rank]} | {text}"))
    # Insertion sort chỉ dịch các đơn đứng sai thứ tự
    for i in range(1, len(valid)):
        item = valid[i]
        j = i - 1
        while j >= 0 and valid[j][0] > item[0]:
            valid[j+1] = valid[j]
            j -= 1
        valid[j+1] = item
    return [item[1] for item in valid] + errors


if __name__ == "__main__":
    orders = [("LZ1001", "Tiêu chuẩn", "08:05"), ("LZ1002", "Nhanh", "08:20"),
              ("LZ1003", " hỏa tốc ", "08:40"), ("LZ1004", "Nhanh", "07:55"),
              ("LZ1005", "Siêu tốc", "08:00"), ("LZ1006", "Hỏa tốc", "08:40"),
              ("LZ1007", "Nhanh", "25:10"), ("LZ0999", "Hỏa tốc", "08:40")]
    for line in dispatch_order(orders):
        print(line)
    print(dispatch_order([]))
