# Phân tích và thiết kế: bảng giờ xe trung chuyển

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `next_departures(times, now, k)` | `times`: list[str] đã sắp xếp tăng dần; `now`: str dạng HH:MM; `k`: int | List mới gồm tối đa k giờ từ now trở đi, giữ nguyên các giờ trùng | now sai: chuỗi `Giờ không hợp lệ: <now>`; k <= 0: []; cuối ngày: list các chuyến còn lại; times rỗng: [] |
| `board_line(times, now)` | `times`: list[str] đã sắp xếp; `now`: str | Chuỗi `Chuyến kế tiếp: HH:MM` | now sai: `Giờ không hợp lệ: <now>`; không còn chuyến hoặc times rỗng: `Hết chuyến hôm nay`; đúng giờ chạy vẫn hiển thị chuyến đó |
| `departures_between(times, start, end)` | `times`: list[str] đã sắp xếp; `start`, `end`: str dạng HH:MM | List mới chứa mọi giờ trong đoạn đóng [start, end] | start sai: thông báo giờ sai của start; end sai: thông báo giờ sai của end; start > end: `Khung giờ không hợp lệ: <start> - <end>`; không có chuyến: [] |

Các giờ được so sánh theo chuỗi vì định dạng HH:MM có độ dài cố định, hai chữ số cho giờ và phút. Thứ tự từ điển vì vậy trùng với thứ tự thời gian. Các hàm không sửa list times; lát cắt tạo list kết quả mới.

## 2. Chọn bisect_left hay bisect_right

- `bisect_left(times, now)`: trả vị trí đầu tiên có giá trị >= now. Dùng cho chuyến kế tiếp vì chuyến đúng giờ hiện tại vẫn còn và phải được giữ lại.
- `bisect_left(times, start)`: lấy vị trí đầu tiên >= start để bao gồm chuyến đúng start.
- `bisect_right(times, end)`: trả vị trí đầu tiên > end để lát cắt vẫn bao gồm tất cả chuyến đúng end, kể cả các giờ trùng.
- Với `next_departures`, lấy lát cắt từ vị trí bisect_left đến tối đa k phần tử. Với `departures_between`, lấy lát cắt từ bisect_left(start) đến bisect_right(end).

List kịch bản: `["05:30", "06:15", "07:00", "07:00", "08:45", "10:30", "13:00", "16:20", "21:00"]`.

| Giờ tra | bisect_left | bisect_right | next_departures (k=3) | departures_between(giờ, giờ) |
|---|---:|---:|---|---|
| 07:00 | 2 | 4 | ["07:00", "07:00", "08:45"] | ["07:00", "07:00"] |
| 13:00 | 6 | 7 | ["13:00", "16:20", "21:00"] | ["13:00"] |
| 21:01 | 9 | 9 | [] | [] |

## 3. Thiết kế từng bước và lưu đồ

### 3.1. next_departures

- B1: Gọi valid_time(now). Nếu sai, trả thông báo giờ không hợp lệ.
- B2: Nếu k <= 0, trả list rỗng.
- B3: Dùng bisect_left tìm vị trí đầu tiên có giờ >= now.
- B4: Trả lát cắt từ vị trí đó đến vị trí đó + k. Lát cắt tự giới hạn ở cuối list và tạo list mới.

### 3.2. board_line

- B1: Gọi next_departures(times, now, 1) để lấy chuyến đầu tiên từ now trở đi.
- B2: Nếu kết quả là chuỗi thông báo lỗi, trả nguyên chuỗi.
- B3: Nếu list kết quả rỗng, trả "Hết chuyến hôm nay".
- B4: Ngược lại, trả "Chuyến kế tiếp: " cộng giờ đầu tiên.

### 3.3. departures_between

- B1: Kiểm tra start trước. Nếu sai, trả thông báo của start.
- B2: Kiểm tra end. Nếu sai, trả thông báo của end.
- B3: Nếu start > end, trả thông báo khung giờ không hợp lệ.
- B4: Dùng bisect_left tìm biên trái để lấy cả start.
- B5: Dùng bisect_right tìm biên phải để lấy cả end.
- B6: Trả lát cắt times[left_index:right_index], không duyệt từng phần tử và không sửa list gốc.

Lưu đồ:

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{start hợp lệ?}
    B -- Không --> C[Trả thông báo giờ start sai]
    B -- Có --> D{end hợp lệ?}
    D -- Không --> E[Trả thông báo giờ end sai]
    D -- Có --> F{start > end?}
    F -- Có --> G[Trả thông báo khung giờ không hợp lệ]
    F -- Không --> H[left = bisect_left times, start]
    H --> I[right = bisect_right times, end]
    I --> J[Trả times left:right]
    C --> K([Kết thúc])
    E --> K
    G --> K
    J --> K
```

## 4. Bộ dữ liệu thử

Các kết quả mong đợi được tính từ list kịch bản trước khi chạy chương trình. Đã chạy thử bằng pytest trên bản mã đã đẩy: 5 test đều đạt (5 passed). Lệnh chạy chương trình cũng in đúng 10 dòng theo kịch bản đề bài.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| board_line(times, "06:50") | Chuyến kế tiếp: 07:00 | Chuyến kế tiếp: 07:00 |
| board_line(times, "07:00") | Chuyến kế tiếp: 07:00 | Chuyến kế tiếp: 07:00 |
| board_line(times, "21:00") và board_line(times, "21:01") | Chuyến kế tiếp: 21:00; Hết chuyến hôm nay | Chuyến kế tiếp: 21:00; Hết chuyến hôm nay |
| next_departures(times, "07:00", 3) | ["07:00", "07:00", "08:45"] | ["07:00", "07:00", "08:45"] |
| departures_between(times, "07:00", "07:00") | ["07:00", "07:00"] | ["07:00", "07:00"] |
| next_departures(times, "20:00", 3) | ["21:00"] | ["21:00"] |
| next_departures(times, "05:00", 0) | [] | [] |
| board_line(times, "7:00") và next_departures(times, "24:00", 2) | Giờ không hợp lệ: 7:00; Giờ không hợp lệ: 24:00 | Giờ không hợp lệ: 7:00; Giờ không hợp lệ: 24:00 |
| departures_between(times, "13:00", "07:00") | Khung giờ không hợp lệ: 13:00 - 07:00 | Khung giờ không hợp lệ: 13:00 - 07:00 |
| board_line([], "06:00") | Hết chuyến hôm nay | Hết chuyến hôm nay |
| 50.000 giờ, 10.000 lần gọi board_line | Hoàn thành dưới 2 giây; list đầu vào không đổi | Test pytest đạt; thời gian toàn bộ 5 test là 0,16 giây trên môi trường kiểm thử |

## 5. Độ phức tạp

Gọi n là số giờ chạy trong list và k là số chuyến tối đa cần lấy.

| Hàm | Thời gian | Bộ nhớ phụ / kết quả | Giải thích |
|---|---|---|---|
| `next_departures` | O(log n + k) | O(k) | bisect_left là O(log n), lát cắt sao chép tối đa k phần tử |
| `board_line` | O(log n) | O(1) | Gọi next_departures với k=1, chỉ lấy tối đa một phần tử |
| `departures_between` | O(log n + m) | O(m) | Hai lần bisect là O(log n); lát cắt sao chép m giờ trong khung |

Nếu duyệt list từ đầu, mỗi lần tra có thể tốn O(n). Với 10.000 lần cập nhật và n = 50.000, cách duyệt có thể phải kiểm tra tới hàng trăm triệu phần tử trong trường hợp xấu. Dùng bisect giảm phần tìm vị trí xuống O(log n) mỗi lần; chi phí lát cắt chỉ phụ thuộc số phần tử thực sự cần trả về.
