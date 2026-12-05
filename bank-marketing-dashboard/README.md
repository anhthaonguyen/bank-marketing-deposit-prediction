# Bank Marketing Campaign — Term Deposit Subscription Dashboard

## 1. Tổng quan dự án
Hệ thống Dashboard phục vụ bài toán **Phân tích và dự đoán khả năng khách hàng đăng ký tiền gửi có kỳ hạn (Term Deposit)** trong chiến dịch marketing ngân hàng
Dự án phân tích hành vi khách hàng và xây dựng mô hình học máy dự đoán khả năng đăng ký tiền gửi có kỳ hạn (Term Deposit) từ dữ liệu chiến dịch telemarketing ngân hàng gồm hơn **41.000** dòng được thu thập từ năm **2008 đến 2010** của UCL. Thông qua việc phân tích dữ liệu khách hàng và xây dựng mô hình dự đoán khả năng đăng ký tiền gửi có kỳ hạn trong chiến dịch marketing ngân hàng, đề án kỳ vọng mang lại các giá trị sau: Thứ nhất, giúp tối ưu chi phí và nguồn lực marketing thông qua việc xác định và ưu tiên tiếp cận nhóm khách hàng có xác suất đăng ký cao, từ đó hạn chế các hoạt động tiếp thị kém hiệu quả đối với khách hàng không tiềm năng. Thứ hai, góp phần nâng cao tỷ lệ đăng ký tiền gửi có kỳ hạn (Term Deposit) nhờ việc tập trung đúng nhóm khách hàng mục tiêu, qua đó cải thiện hiệu quả của chiến dịch marketing và gia tăng doanh thu từ sản phẩm tiền gửi.

- **Tableau Public:** [Xem Dashboard tại đây](https://public.tableau.com/app/profile/nguy.n.th.th.o4152/viz/Nhm5_25_1_49K29_2/Story1)

---

## 2. Các chỉ số KPI tổng quan
Hệ thống hiển thị nhóm thẻ KPI ở phần đầu để theo dõi nhanh quy mô, mức độ chuyển đổi và cường độ tương tác telemarketing:

| Chỉ số | Giá trị | Ý nghĩa vận hành |
| :--- | :--- | :--- |
| **Total Clients** | 11.162 | Tổng số khách hàng trong tập dữ liệu chiến dịch |
| **Total Subscription** | 5.289 | Tổng số khách hàng đăng ký tiền gửi có kỳ hạn (`yes`) |
| **Subscription Rate** | 47,38% (0,4738) | Tỷ lệ chuyển đổi thực tế của chiến dịch |
| **Avg. Duration** | 372 giây | Thời lượng cuộc gọi trung bình (hơn 6 phút/cuộc gọi) |
| **Total Calls** | 27.999 | Tổng số cuộc gọi đã thực hiện (trung bình ~2,5 lần/khách hàng) |


---

## 3. Kiến trúc hệ thống Dashboard (3 màn hình)
Hệ thống gồm 3 màn hình chính liên kết bằng thanh điều hướng bên trái, sử dụng bảng màu xanh ngọc chủ đạo và bố cục dạng lưới (grid layout):

### 3.1. Dashboard 1: Tổng quan chiến dịch (`Overview`)
Cung cấp bức tranh toàn cảnh về hiệu suất chuyển đổi, phân bổ theo thời gian và đặc điểm nhân khẩu học:
- **Tỷ lệ đăng ký:** Donut chart so sánh nhóm đăng ký (`47,384%`) và không đăng ký (`52,616%`).
- **Số khách hàng theo tháng:** Biểu đồ kết hợp cột và đường theo dõi quy mô tiếp cận và hiệu quả theo từng tháng.
- **Tỷ lệ đăng ký theo độ tuổi:** Phân tích phân phối độ tuổi kết hợp xu hướng tỷ lệ đăng ký.
- **Tỷ lệ đăng ký theo học vấn:** So sánh tỷ lệ đăng ký giữa các nhóm `primary` (`39,4%`), `secondary` (`44,7%`), `unknown` (`50,7%`) và `tertiary` (`54,1%`).
- **Tỷ lệ đăng ký theo ngành nghề:** Xếp hạng tỷ lệ chuyển đổi theo từng nghề nghiệp (nổi bật ở `student` `74,7%`, `retired` `66,3%`, `unemployed` `56,6%`, `management` `50,7%`).
- **Thời lượng cuộc gọi và số lần liên hệ:** Biểu đồ phân tán (`duration` theo `deposit`) thể hiện tương quan giữa thời lượng gọi, số lần gọi và kết quả đăng ký.
![Dashboard Tổng quan](assets/Dashboard%20T%E1%BB%95ng%20Quan.jpg)

### 3.2. Dashboard 2: Phân tích đặc điểm khách hàng (`Clients`)
Giải thích sâu hành vi tài chính, nhân khẩu học và lịch sử tương tác của từng nhóm khách hàng:
- **Chân dung khách hàng:** Các biểu đồ tròn/donut theo độ tuổi (tập trung ở `26–35` và `36–45`), nghề nghiệp (`management`, `blue-collar`, `technician`), tình trạng hôn nhân (`married` `56,90%`), kênh liên hệ (`cellular` `72,05%`), lịch sử liên hệ và kết quả chiến dịch trước.
- **Tình trạng vay nợ:** Tỷ lệ vay mua nhà (`housing`: `47,31%` có vay / `52,69%` không vay) và vay cá nhân (`loan`: `13,08%` có vay / `86,92%` không vay).
- **Kết quả của chiến dịch trước:** Phân tích tỷ trọng `poutcome` (đặc biệt tỷ lệ `unknown` cao ở đa số phân khúc) theo nhóm tuổi, kênh liên hệ, học vấn và tình trạng hôn nhân.
- **Campaign Analysis:** Phân tích giá trị trung bình của chỉ số đo lường được chọn (`balance`, `duration`, `pdays`) theo từng đặc điểm khách hàng.
- **Tình trạng nợ của khách hàng:** Đánh giá các loại nghĩa vụ tài chính (`default`, `loan`, `housing`) theo từng phân khúc nhân khẩu học.
- **Ảnh hưởng của thời lượng:** Boxplot so sánh phân bố `duration` giữa hai nhóm `Đăng ký` và `Không đăng ký`.
![Dashboard Khách hàng](assets/Dashboard%20Kh%C3%A1ch%20H%C3%A0ng.jpg)

### 3.3. Dashboard 3: Hiệu quả chiến dịch marketing (`Campaign`)
Đánh giá cách thức triển khai chiến dịch theo tần suất gọi, thời gian, nhóm khách hàng mới/cũ và thời lượng cuộc gọi:
- **Số lần liên hệ trước và trong chiến dịch:** Butterfly chart đối sánh `previous` và `campaign` theo nghề nghiệp, độ tuổi và tình trạng hôn nhân.
- **Hiệu quả chiến dịch theo tháng và ngày:** Biểu đồ cột và đường theo dõi khối lượng khách hàng và xu hướng hiệu quả theo tháng cũng như từng ngày trong tháng (1–31).
- **Subscription Rate:** Đối sánh tỷ lệ đăng ký giữa khách hàng mới (`New`) và khách hàng đã liên hệ trước đó (`Old`) theo nhóm tuổi và nghề nghiệp.
- **Kết quả chiến dịch:** So sánh số lượng người đăng ký (`Subscribers`) và không đăng ký (`Non-Subscribers`) theo độ tuổi, tình trạng hôn nhân và lịch sử liên hệ.
- **Duration vs Sub Rate:** Biểu đồ cột và đường phân nhóm thời lượng cuộc gọi (`0–100s`, `101–200s`, `201–300s`, `301–600s`, `601–1200s`, `1200+s`) cùng xu hướng tỷ lệ đăng ký.
![Dashboard Hiệu quả Chiến dịch](assets/Dashboard%20Hi%E1%BB%87u%20qu%E1%BA%A3%20Chi%E1%BA%BFn%20d%E1%BB%8Bch.jpg)

---

## 4. Bộ lọc, Tham số & Tương tác (Filter, Parameter, Action)
- **Filters:** `Tháng`, `Nhóm tuổi`, `Ngành nghề`, `Debt type`, `Subscriptions`, `Age of Job` — đồng bộ cập nhật toàn bộ KPI và biểu đồ khi thay đổi lựa chọn.
- **Parameters:**
  - *Measure Parameter / Chỉ số đo lường:* Chuyển đổi giữa `balance`, `duration`, `pdays`.
  - *Customer Attribute / Đặc điểm KH:* Chuyển đổi góc nhìn theo `Nhóm tuổi`, `contact`, `education`, `job`, `marital`, `poutcome`, `pday type`.
  - *Debt type:* Chuyển đổi giữa các nghĩa vụ nợ (`default`, `loan`, `housing`).
- **Actions:** *Filter Action* (nhấp chọn trực tiếp trên biểu đồ để lọc chéo), *Tooltip Action* (hiển thị chi tiết khi di chuột) và thao tác *Keep Only / Exclude*.

---

## 5. Các Insight & Đề xuất chính
- **Chất lượng danh sách (lead quality) quan trọng hơn quy mô:** Tháng 5 có lượng khách liên hệ cao nhất (2.824 khách) nhưng tỷ lệ đăng ký thấp (32,8%); ngược lại, các tháng cuối năm và một số tháng quy mô nhỏ hơn ghi nhận tỷ lệ chuyển đổi cao hơn đáng kể.
- **Thời lượng và tần suất gọi:** Cuộc gọi dài hơn (đặc biệt từ khoảng 300–500 giây trở lên) gắn với khả năng đăng ký cao hơn, và hiệu quả thuyết phục rõ nét ở những lần liên hệ đầu; gọi quá nhiều lần làm giảm hiệu quả chuyển đổi.
- **Phân khúc tiềm năng:** Nhóm lớn tuổi (`retired` và nhóm trên 60 tuổi), nhóm có học vấn `tertiary` và nhóm từng phản hồi tích cực ở chiến dịch trước (`poutcome = success`) có tỷ lệ đăng ký nổi bật.
- **Định hướng tối ưu:** Ưu tiên phân khúc chuyển đổi cao, cá nhân hóa thông điệp theo vòng đời tài chính, nâng cao chất lượng cuộc gọi ngay từ lần đầu, tận dụng dữ liệu lịch sử chiến dịch và phân bổ nguồn lực vào giai đoạn có nhu cầu tiết kiệm cao (cuối năm).
