# Phân tích và thiết kế: kỳ dòng tiền thấp nhất Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem dòng tiền từng ngày | Không cần nhập | Danh sách dòng tiền ròng của 15 ngày và số ngày | Không có |
| 2. Chọn giải pháp | Số nguyên 1 hoặc 2 | `Đang dùng giải pháp 1` hoặc `Đang dùng giải pháp 2` | `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 3. Tìm kỳ thấp nhất | Số nguyên k | Ngày bắt đầu, ngày kết thúc và tổng dòng tiền của kỳ thấp nhất | `Lỗi: Số ngày phải là số nguyên từ 1 đến n` |
| 4. Tìm nhiều độ dài kỳ | Chuỗi chứa các số nguyên, phân cách bằng dấu chấm phẩy | Kết quả kỳ thấp nhất tương ứng với từng độ dài hợp lệ | `Lỗi: Số thứ m: ...` hoặc `Lỗi: Chưa nhập số ngày nào` |
| 5. Đo hai giải pháp | Không cần nhập | Thời gian thực hiện hai thuật toán với n = 2.000, 4.000, 8.000 | Không có |
| 6. Thoát | Không cần nhập | Thông báo kết thúc chương trình | Không có |

### Các trường hợp đặc biệt

- Dữ liệu `[4, 9, 6]`, k = 2: kết quả `(1, 13)`, vì tất cả tổng đều dương.
- Dữ liệu `[5, -2, -2, 5, -4]`, k = 2: kết quả `(2, -4)`, vì hai kỳ có tổng bằng nhau và chọn kỳ xuất hiện sớm nhất.
- k = 1: tìm ngày có dòng tiền thấp nhất.
- k bằng số phần tử: chỉ có một kỳ hợp lệ, kết quả là tổng toàn bộ danh sách.
- k <= 0, k lớn hơn số phần tử hoặc danh sách rỗng: hàm nghiệp vụ trả về `None`.
- Dữ liệu dài 300.000 ngày, k = 100.000: giải pháp 2 cần hoàn thành trong 2 giây.

## 2. Luồng chương trình

1. Khởi tạo danh sách dòng tiền bằng hàm `make_flows()`.
2. Chọn giải pháp mặc định là giải pháp 2.
3. Hiển thị menu chính gồm 6 chức năng.
4. Nhận lựa chọn của người dùng.
5. Xử lý theo chức năng:
   - Chức năng 1: hiển thị dòng tiền từng ngày.
   - Chức năng 2: cho phép chọn giải pháp 1 hoặc 2.
   - Chức năng 3: nhập k, kiểm tra hợp lệ rồi tìm kỳ có tổng nhỏ nhất.
   - Chức năng 4: nhập nhiều giá trị k, kiểm tra từng giá trị và in kết quả.
   - Chức năng 5: gọi hàm benchmark để so sánh hai giải pháp.
   - Chức năng 6: kết thúc chương trình.
6. Nếu dữ liệu nhập sai, in thông báo bắt đầu bằng `Lỗi:` và quay lại menu.
7. Lặp lại cho đến khi người dùng chọn thoát.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

### 3.1. Giải pháp 1 – Cộng lại từng kỳ

**Ý tưởng:**

Duyệt tất cả vị trí bắt đầu có thể của một kỳ. Với mỗi vị trí, tính tổng k phần tử liên tiếp. Sau đó so sánh tổng vừa tính với tổng nhỏ nhất hiện tại.

Nếu tổng mới nhỏ hơn tổng kỷ lục thì cập nhật ngày bắt đầu và tổng. Nếu bằng nhau thì giữ kết quả cũ để bảo đảm chọn kỳ xuất hiện sớm nhất.

**Ví dụ:**

Dữ liệu:

`[12, -5, -8, 20, -3, -15, -9, -17, 30, -2, -6, -11, -4, 25, -20]`

Với k = 3:

- Ngày 1–3: 12 - 5 - 8 = -1.
- Ngày 2–4: -5 - 8 + 20 = 7.
- Ngày 3–5: -8 + 20 - 3 = 9.
- Ngày 4–6: 20 - 3 - 15 = 2.
- Ngày 5–7: -3 - 15 - 9 = -27.
- Ngày 6–8: -15 - 9 - 17 = -41.
- Ngày 7–9: -9 - 17 + 30 = 4.

Tiếp tục tính các kỳ còn lại, kết quả nhỏ nhất là -41 tại ngày 6–8.

**Mã giả:**

```text
worst_period_v1(flows, k):
    nếu flows rỗng hoặc k không hợp lệ:
        trả về None

    tổng_nhỏ_nhất = tổng k phần tử đầu tiên
    ngày_bắt_đầu = 1

    duyệt start từ 1 đến n-k+1:
        tổng = 0

        duyệt i từ start đến start+k-1:
            tổng = tổng + flows[i]

        nếu tổng < tổng_nhỏ_nhất:
            tổng_nhỏ_nhất = tổng
            ngày_bắt_đầu = start

    trả về (ngày_bắt_đầu, tổng_nhỏ_nhất)
```

**Độ phức tạp:**

- Thời gian: O(n × k).
- Bộ nhớ phụ: O(1).

### 3.2. Giải pháp 2 – Cửa sổ trượt

**Ý tưởng:**

Thay vì tính lại toàn bộ k phần tử ở mỗi kỳ, ta chỉ tính tổng kỳ đầu tiên. Khi chuyển sang kỳ tiếp theo, cộng phần tử mới đi vào cửa sổ và trừ phần tử cũ ra khỏi cửa sổ.

Công thức:

`Tổng mới = Tổng cũ + Phần tử mới - Phần tử bị loại`

Với chỉ số `right` bắt đầu từ 0:

`start = right - k + 2`

Đây là ngày bắt đầu tính từ 1 của cửa sổ mới.

**Hình minh họa với k = 3:**

```text
Dữ liệu:
[12, -5, -8, 20, -3, -15, -9, -17, 30, ...]

Cửa sổ 1:
[12, -5, -8] → Tổng = -1

Cửa sổ 2:
     [-5, -8, 20] → Tổng = 7

Cửa sổ 3:
          [-8, 20, -3] → Tổng = 9

Cửa sổ 4:
               [20, -3, -15] → Tổng = 2

Cửa sổ 5:
                     [-3, -15, -9] → Tổng = -27

Cửa sổ 6:
                           [-15, -9, -17] → Tổng = -41
```

**Mã giả:**

```text
worst_period_v2(flows, k):
    nếu flows rỗng hoặc k không hợp lệ:
        trả về None

    tổng = tổng k phần tử đầu tiên

    kỷ_lục = tổng
    ngày_bắt_đầu = 1

    duyệt right từ k đến n-1:
        tổng = tổng + flows[right] - flows[right-k]

        start = right - k + 2

        nếu tổng < kỷ_lục:
            kỷ_lục = tổng
            ngày_bắt_đầu = start

    trả về (ngày_bắt_đầu, kỷ_lục)
```

**Tại sao kỷ lục ban đầu không được là 0?**

Nếu đặt kỷ lục ban đầu bằng 0, khi tất cả tổng các kỳ đều dương, thuật toán sẽ không cập nhật được kết quả. Ví dụ `[4, 9, 6]`, k = 2 có tổng các kỳ là 13 và 15. Kết quả đúng phải là `(1, 13)`, không phải 0.

Do đó, cần lấy tổng của cửa sổ đầu tiên làm kỷ lục ban đầu.

**Độ phức tạp:**

- Thời gian: O(n).
- Bộ nhớ phụ: O(1).

## 4. Chạy tay giải pháp 2 với kỳ 3 ngày

Dữ liệu:

`[12, -5, -8, 20, -3, -15, -9, -17, 30, -2, -6, -11, -4, 25, -20]`

Với k = 3, tổng ban đầu:

`12 + (-5) + (-8) = -1`

| Kỳ | Ngày thêm vào | Ngày bỏ ra | Tổng | Kỷ lục |
|---|---|---|---:|---:|
| 1 (ngày 1–3) | 1, 2, 3 | Không có | -1 | -1 |
| 2 (ngày 2–4) | 4 (+20) | 1 (+12) | 7 | -1 |
| 3 (ngày 3–5) | 5 (-3) | 2 (-5) | 9 | -1 |
| 4 (ngày 4–6) | 6 (-15) | 3 (-8) | 2 | -1 |
| 5 (ngày 5–7) | 7 (-9) | 4 (+20) | -27 | -27 |
| 6 (ngày 6–8) | 8 (-17) | 5 (-3) | -41 | -41 |

Kết quả sau sáu kỳ đầu: ngày 6–8 có tổng dòng tiền ròng nhỏ nhất là -41 triệu đồng.

## 5. Số âm và cửa sổ trượt

Thuật toán cửa sổ trượt vẫn hoạt động chính xác khi dữ liệu có số âm.

Lý do: mỗi lần dịch cửa sổ, thuật toán chỉ cần loại bỏ phần tử đầu tiên của cửa sổ cũ và thêm phần tử tiếp theo vào cửa sổ mới.

Công thức:

`Tổng mới = Tổng cũ + Phần tử mới - Phần tử cũ`

Công thức này đúng với cả số âm, số dương và số 0.

Ví dụ:

- Tổng cũ: -1.
- Phần tử mới: 20.
- Phần tử bị loại: 12.
- Tổng mới: -1 + 20 - 12 = 7.

Vì vậy, không cần tách riêng trường hợp dữ liệu âm hay dương.

## 6. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm hơn vì phải tính lại tổng từng kỳ | Nhanh hơn vì chỉ cập nhật tổng khi dịch cửa sổ |
| Bộ nhớ | O(1) | O(1) |
| Độ dễ đọc | Rất dễ hiểu, cách làm trực tiếp | Cần hiểu nguyên lý cửa sổ trượt |
| Dễ bảo trì | Dễ sửa đổi và kiểm tra | Cần chú ý chỉ số và cập nhật cửa sổ |
| Phù hợp bối cảnh | Phù hợp dữ liệu nhỏ hoặc kiểm tra kết quả | Phù hợp lịch sử giao dịch lớn và xử lý thường xuyên |

**Phiên bản Python, máy đo:**

- Python: [Điền phiên bản Python thực tế]
- Máy đo: [Điền CPU và RAM của máy tính]

**Kết quả benchmark:**

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 2.000 | [Số đo thực tế] | [Số đo thực tế] |
| 4.000 | [Số đo thực tế] | [Số đo thực tế] |
| 8.000 | [Số đo thực tế] | [Số đo thực tế] |

Nhận xét:

- Khi số ngày tăng, thời gian của giải pháp 1 tăng nhanh do phải tính lại tổng từng kỳ.
- Giải pháp 2 chỉ duyệt danh sách một lần nên thời gian tăng gần tuyến tính theo số ngày.
- Hai giải pháp sử dụng bộ nhớ phụ O(1), không cần tạo danh sách tổng các kỳ mới.

## 7. Lựa chọn

Chọn **giải pháp 2 – Cửa sổ trượt** làm giải pháp mặc định cho chương trình Techcombank Cash Flow CLI.

Lý do:

1. Có độ phức tạp thời gian O(n), nhanh hơn O(n × k) của giải pháp 1.
2. Phù hợp với dữ liệu lịch sử lớn, đặc biệt trường hợp 300.000 ngày và kỳ 100.000 ngày.
3. Không cần tạo thêm danh sách nên bộ nhớ phụ chỉ O(1).
4. Xử lý chính xác dữ liệu âm, dương và trường hợp có nhiều kỳ cùng tổng.
5. Giải pháp 1 vẫn được giữ lại để đối chiếu kết quả và đo hiệu năng.

Như vậy, chương trình sử dụng giải pháp 2 mặc định, đồng thời cho phép người dùng chuyển sang giải pháp 1 khi cần so sánh hoặc kiểm tra.