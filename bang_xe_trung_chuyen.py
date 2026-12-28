"""Bảng giờ xe trung chuyển: tra chuyến bằng bisect."""
from bisect import bisect_left, bisect_right


def valid_time(t):
    """Có sẵn. True nếu t đúng dạng "HH:MM" với giờ 00–23, phút 00–59."""
    return len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit() and int(t[:2]) < 24 and int(t[3:]) < 60


def next_departures(times, now, k):
    """List tối đa k giờ chạy đầu tiên từ now trở đi, gồm chuyến đúng now."""
    if not valid_time(now):
        return f"Giờ không hợp lệ: {now}"
    if k <= 0:
        return []

    # bisect_left giữ lại các chuyến có giờ đúng bằng now.
    start_index = bisect_left(times, now)
    return times[start_index:start_index + k]


def board_line(times, now):
    """Dòng bảng điện tử: chuyến kế tiếp, hết chuyến hoặc thông báo giờ sai."""
    departures = next_departures(times, now, 1)
    if isinstance(departures, str):
        return departures
    if not departures:
        return "Hết chuyến hôm nay"
    return f"Chuyến kế tiếp: {departures[0]}"


def departures_between(times, start, end):
    """List giờ chạy trong khung đóng [start, end], gồm cả hai đầu."""
    if not valid_time(start):
        return f"Giờ không hợp lệ: {start}"
    if not valid_time(end):
        return f"Giờ không hợp lệ: {end}"
    if start > end:
        return f"Khung giờ không hợp lệ: {start} - {end}"

    # bisect_left lấy cả chuyến đúng start ở biên trái.
    left_index = bisect_left(times, start)
    # bisect_right lấy cả chuyến đúng end ở biên phải.
    right_index = bisect_right(times, end)
    return times[left_index:right_index]


if __name__ == "__main__":
    times = ["05:30", "06:15", "07:00", "07:00", "08:45", "10:30", "13:00", "16:20", "21:00"]
    for now in ["06:50", "07:00", "21:00", "21:01", "7:00"]:
        print(now, "|", board_line(times, now))
    print(next_departures(times, "07:00", 3))
    print(next_departures(times, "20:00", 3))
    print(departures_between(times, "07:00", "13:00"))
    print(departures_between(times, "13:00", "07:00"))
    print(board_line([], "06:00"))
