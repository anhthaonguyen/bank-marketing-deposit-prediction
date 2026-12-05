# bank-marketing-deposit-prediction
# 🏦 Bank Marketing Term Deposit Analytics & Predictive Modeling System
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tableau](https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=Tableau&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)

## 📌 Giới thiệu dự án

Dự án phân tích dữ liệu chiến dịch tiếp thị trực tiếp qua điện thoại (telemarketing) trong lĩnh vực ngân hàng bán lẻ và xây dựng hệ thống dự đoán khả năng khách hàng đăng ký tiền gửi có kỳ hạn (*Term Deposit*) dựa trên bộ dữ liệu *Bank Marketing Dataset* (41.000 bản ghi từ UCI Machine Learning Repository). Dự án giúp chuyển dịch từ cách tiếp cận đại trà sang *data-driven marketing*, tối ưu phân bổ nguồn lực, phân khúc khách hàng và hỗ trợ ra quyết định kinh doanh.

## 🔄 Workflow của dự án

Quy trình triển khai dự án được tổ chức qua 7 bước chính:

* **Bước 1 — Xác định vấn đề kinh doanh:** Dự đoán khả năng khách hàng đăng ký *Term Deposit* và hỗ trợ tối ưu chiến dịch marketing.


* **Bước 2 — Thu thập dữ liệu:** Khai thác *Bank Marketing Dataset* từ UCI Machine Learning Repository.


* **Bước 3 — Hiểu & Tiền xử lý dữ liệu:** Kiểm tra chất lượng dữ liệu, xử lý giá trị bất thường/ngoại lai, biến đổi và chuẩn hóa dữ liệu.


* **Bước 4 — Khám phá dữ liệu (EDA):** Phân tích cấu trúc dữ liệu, phân phối biến mục tiêu, phân tích đơn biến và hai biến để rút ra *insight*.


* **Bước 5 — Trực quan hóa dữ liệu:** Xây dựng hệ thống dashboard phân tích tổng quan chiến dịch, chân dung khách hàng và hiệu quả marketing.


* **Bước 6 — Phân cụm, huấn luyện & đánh giá mô hình:** Phân khúc khách hàng hỗn hợp bằng K-Prototypes; huấn luyện và tinh chỉnh các mô hình *Logistic Regression*, *Decision Tree*, *Random Forest*, *Gradient Boosting* bằng `GridSearchCV` (5-fold CV); đánh giá trên tập kiểm tra và giải thích kết quả bằng SHAP.


* **Bước 7 — Rút insight, đề xuất giải pháp & triển khai web:** Tổng hợp yếu tố tác động mạnh nhất, đề xuất chiến lược cho từng nhóm khách hàng và triển khai ứng dụng dự đoán trực quan trên giao diện web Streamlit.


## 🎯 Các tính năng nổi bật

* **Khám phá & Trực quan hóa dữ liệu (EDA & Dashboards):** Phân tích toàn diện 11.162 khách hàng qua các góc nhìn tổng quan chiến dịch (*Overview*), phân tích khách hàng (*Clients*) và hiệu quả chiến dịch (*Campaign*) theo thời gian, vòng đời tài chính, tần suất gọi và thời lượng cuộc gọi.
* **Xem dashboard tại đây**: [Xem Dashboard tại đây](https://public.tableau.com/app/profile/nguy.n.th.th.o4152/viz/Nhm5_25_1_49K29_2/Story1)
![Dashboard Tổng quan](assets/Dashboard%20T%E1%BB%95ng%20Quan.jpg)

* **Phân khúc khách hàng hỗn hợp (K-Prototypes Clustering):** Phân chia khách hàng thành $k = 5$ cụm từ dữ liệu kết hợp cả biến số và biến phân loại, làm rõ sự khác biệt về tỷ lệ chuyển đổi (từ 31,5% đến 65,9%).


* **Dự đoán & Tối ưu mô hình phân loại:** So sánh các mô hình truyền thống và *ensemble learning*, tối ưu siêu tham số bằng `GridSearchCV` (5-fold CV) và chọn *Gradient Boosting* làm mô hình tốt nhất (`Test F1 = 0.8564`, `ROC-AUC = 0.9277`).


* **Giải thích mô hình minh bạch (SHAP):** Phân tích cả mức toàn cục (*Summary plot*, *Bar plot*, *Grouped SHAP importance* theo biến gốc) và mức cá thể (*Waterfall plot*) để xác định các biến chi phối mạnh nhất.


* **Triển khai ứng dụng web tương tác (Streamlit):** Nạp mô hình đã lưu (`best_model.pkl`) vào ứng dụng web cho phép nhập thông tin khách hàng và hiển thị xác suất đăng ký, nhãn dự đoán cùng mức đánh giá ưu tiên tiếp cận.



## 🛠️ Công nghệ sử dụng

* **Ngôn ngữ & Xử lý dữ liệu:** Python, Pandas, NumPy.


* **Phân cụm & Học máy:** Scikit-learn (`K-Prototypes`, `LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`, `GradientBoostingClassifier`, `GridSearchCV`, `StratifiedShuffleSplit`, `ColumnTransformer`, `StandardScaler`, `OneHotEncoder`, `LabelEncoder`), `joblib`.


* **Giải thích mô hình:** SHAP (`TreeExplainer`).


* **Trực quan hóa & Triển khai web:** Matplotlib/Seaborn/BI Dashboards, Streamlit.



## 🗂️ Mô tả bộ dữ liệu (Dataset Overview)

Bộ dữ liệu sử dụng là *Bank Marketing Dataset* (từ UCI Machine Learning Repository), gồm **11.162 dòng** và **17 biến** (7 biến số, 10 biến phân loại), không có giá trị thiếu (`missing values = 0`) và không có bản ghi trùng lặp (`duplicated = 0`). Biến mục tiêu `deposit` có phân phối khá cân bằng: **52,6%** (`no`) và **47,4%** (`yes`).

| STT | Tên biến | Kiểu dữ liệu | Mô tả |
| --- | --- | --- | --- |
| 1 | `age` | Numeric | Tuổi của khách hàng |
| 2 | `job` | Categorical | Nghề nghiệp (`admin.`, `blue-collar`, `entrepreneur`, `housemaid`, `management`, `retired`, `self-employed`, `services`, `student`, `technician`, `unemployed`, `unknown`) |
| 3 | `marital` | Categorical | Tình trạng hôn nhân (`divorced`, `married`, `single`, `unknown`) |
| 4 | `education` | Categorical | Trình độ học vấn (`primary`, `secondary`, `tertiary`, `unknown`) |
| 5 | `default` | Categorical | Khách hàng có nợ xấu hay không (`yes`, `no`, `unknown`) |
| 6 | `housing` | Categorical | Khách hàng có khoản vay mua nhà hay không (`yes`, `no`, `unknown`) |
| 7 | `loan` | Categorical | Khách hàng có khoản vay cá nhân hay không (`yes`, `no`, `unknown`) |
| 8 | `balance` | Numeric | Số dư trung bình của khách hàng trong tài khoản |
| 9 | `contact` | Categorical | Hình thức liên hệ marketing (`cellular`, `telephone`, `unknown`) |
| 10 | `month` | Categorical | Tháng thực hiện lần liên hệ cuối trong chiến dịch |
| 11 | `day` | Numeric | Ngày trong tháng thực hiện liên hệ cuối |
| 12 | `duration` | Numeric | Thời lượng cuộc gọi marketing gần nhất (giây); ảnh hưởng mạnh đến target nhưng chỉ biết sau cuộc gọi |
| 13 | `campaign` | Numeric | Số lần liên hệ với khách hàng trong chiến dịch hiện tại (bao gồm lần liên hệ cuối) |
| 14 | `pdays` | Numeric | Số ngày kể từ lần liên hệ gần nhất của chiến dịch trước (`-1` hoặc `999` biểu thị chưa từng liên hệ trước đó) |
| 15 | `previous` | Numeric | Số lần liên hệ với khách hàng trong các chiến dịch marketing trước |
| 16 | `poutcome` | Categorical | Kết quả của chiến dịch marketing trước đó (`failure`, `nonexistent`/`unknown`, `success`, `other`) |
| 17 | `deposit` | Binary | Biến mục tiêu: khách hàng có đăng ký tiền gửi có kỳ hạn hay không (`yes` / `no`)

---

## 📊 1. Khám phá & Trực quan hóa dữ liệu (EDA & Dashboards)

### Bước 1.1: Kiểm tra cấu trúc, chất lượng và phân phối dữ liệu

* **Cấu trúc & chất lượng:** Dữ liệu có 11.162 quan sát, 17 cột, 0 giá trị thiếu và 0 bản ghi trùng lặp. Các biến số như `balance` và `duration` lệch phải mạnh, có nhiều giá trị ngoại lệ.


* **Phân tích đơn biến:** Khách hàng tập trung nhiều ở độ tuổi 30–50, nghề nghiệp phổ biến là `management`, `blue-collar`, `technician`; phần lớn đã kết hôn (`married`: 6.351), học vấn `secondary` (5.476) và `tertiary` (3.689), ít nợ xấu (`default = no`: 10.994), đa số không vay cá nhân (`loan = no`: 9.702) và kênh liên hệ chủ yếu là `cellular` (8.042).


* **Phân tích hai biến & Insight chính:**
* **Thời lượng gọi (`duration`):** Nhóm đăng ký (`yes`) có trung vị thời lượng gọi cao hơn rõ rệt so với nhóm không đăng ký (`no`); các cuộc gọi vượt ngưỡng 301 giây có tỷ lệ chốt tăng vọt.


* **Lịch sử chiến dịch (`poutcome`, `previous`, `pdays`):** Nhóm có kết quả chiến dịch trước thành công (`poutcome = success`) đạt tỷ lệ đăng ký khoảng **91,3%**; liên hệ lại sau **30–90 ngày** cho hiệu quả chuyển đổi cao nhất.


* **Tần suất gọi (`campaign`):** Nhóm được gọi **1–2 lần** đạt tỷ lệ chuyển đổi cao nhất (~50%), sau đó giảm dần khi tăng số lần gọi (3–5, 6–10, 10+).


* **Đặc điểm nhân khẩu học & tài chính:** Khách hàng không vay mua nhà (~57,0% vs ~36,6%), không vay cá nhân (~49,5% vs ~33,2%), không nợ xấu (~47,6% vs ~31,0%), học vấn `tertiary` (~54,1%), tình trạng `single` (~54,3%) và nhóm nghề `student` (~74,7%), `retired` (~66,3%) có tỷ lệ đăng ký cao hơn.





### Bước 1.2: Hệ thống 3 Dashboard trực quan hóa

* **Campaign Overview Dashboard:** Tổng hợp quy mô 11.162 khách hàng, 5.289 lượt đăng ký (tỷ lệ ~47,38%), thời lượng gọi trung bình 372 giây; chỉ ra tháng 5 bùng nổ số lượng gọi nhưng pha loãng hiệu suất, trong khi cuối năm (tháng 9–12) và nhóm tuổi lớn có tỷ lệ chuyển đổi nổi bật.


* **Clients Dashboard:** Phân tích chân dung khách hàng theo vòng đời tài chính (nhóm 26–45 tuổi thiên về xây dựng tài sản/vay vốn, nhóm 56+ tuổi có số dư cao hơn và thiên về tích lũy/bảo toàn tài sản), tình trạng nợ và tác động của thời lượng gọi.


* **Campaign Dashboard:** Đánh giá hiệu quả tiếp cận theo số lần gọi trước/trong chiến dịch, tháng/ngày, tỷ lệ đăng ký theo từng nhóm (*New* vs *Old*) và tương quan giữa thời lượng cuộc gọi với tỷ lệ đăng ký.



---

## 🧩 2. Phân cụm khách hàng (K-Prototypes Clustering)

### Bước 2.1: Tiền xử lý và lựa chọn biến phân cụm

* Loại bỏ `deposit` (biến mục tiêu dùng cho hậu kiểm), `duration` (tránh rò rỉ thông tin vì chỉ có sau cuộc gọi) và các biến `day`, `month`, `contact` (thiên về thời điểm/kênh triển khai chiến dịch).


* **Feature engineering:** Tạo `previously_contacted` (`no`/`yes` khi `pdays == -1`) và `pdays_clean` (thay `-1` bằng `0`).


* **Biến đổi & chuẩn hóa:** Áp dụng `np.log1p` cho `balance` (sau khi `clip(lower=0)`), `campaign`, `previous` để tạo `balance_log`, `campaign_log`, `previous_log`; sau đó chuẩn hóa biến số bằng `StandardScaler()`.



### Bước 2.12: Phân cụm khách hàng hỗn hợp (K-Prototypes Clustering — k = 5)

Phân khúc khách hàng được thực hiện bằng thuật toán **K-Prototypes** trên tập dữ liệu kết hợp cả biến số (đã biến đổi `log1p` và chuẩn hóa) và biến phân loại, nhằm nhận diện các nhóm khách hàng có hành vi tài chính và mức độ phản hồi chiến dịch *Term Deposit* khác nhau. Số cụm k = 5 được lựa chọn bằng phương pháp **Elbow** trên giá trị hàm *Cost* khi khảo sát k thuộc [2,10]

#### 📊 Tổng hợp hồ sơ 5 cụm khách hàng

| Cụm | Quy mô | Tỷ lệ đăng ký (`deposit=yes`) | Đặc trưng nổi bật | Định hướng tiếp cận |
| --- | --- | --- | --- | --- |
| **Cluster 2** | 2.495 | **65,9%** | Tuổi trung bình ~40,7; số dư (`balance`) ~1.700; số lần gọi hiện tại thấp (`campaign` ~1,9) nhưng lịch sử gọi trước cao (`previous` ~3,5) và `previously_contacted = yes` | **Ưu tiên hàng đầu:** Nhóm quen thuộc với sản phẩm và có lịch sử tương tác tích cực, dễ chốt chuyển đổi nhất |
| **Cluster 0** | 2.127 | **49,2%** | Tuổi cao nhất (~56); nghề nghiệp phổ biến là `retired`; số dư trung bình cao nhất (~2.444); tỷ lệ vay mua nhà hoặc vay cá nhân thấp | **Tập trung tích lũy & an toàn:** Nhấn mạnh tính ổn định, bảo toàn vốn và lợi suất kỳ hạn phù hợp với mục tiêu tích lũy dài hạn |
| **Cluster 4** | 3.499 | **46,6%** | Tuổi trẻ nhất (~33,4); phổ biến `single`, `management`; đa số có khoản vay mua nhà (`housing = yes`) | **Tập trung linh hoạt & tiện lợi:** Nhóm đông nhất, giới thiệu gói kỳ hạn linh hoạt gắn với kế hoạch quản lý tài chính cá nhân |
| **Cluster 1** | 1.549 | **32,1%** | Tần suất gọi trong chiến dịch hiện tại rất cao (`campaign` ~6,9), `previous` gần như bằng 0; chủ yếu `management`, `married` | **Tối ưu tần suất gọi:** Tránh gọi lặp lại quá nhiều gây mệt mỏi cho khách hàng khi hiệu quả chuyển đổi thấp |
| **Cluster 3** | 1.492 | **31,5%** | Nghề nghiệp phổ biến là `blue-collar`; số dư trung bình âm (-127,7); đa số có `housing = yes` | **Điều chỉnh kỳ vọng & chiến lược:** Nhóm có dư địa tích lũy tài chính hạn chế hơn, cần cân nhắc nguồn lực trước khi đẩy mạnh chào bán tiền gửi |

---

## 🤖 3. Huấn luyện, đánh giá & giải thích mô hình dự đoán

### Bước 3.1: Chia dữ liệu và xây dựng pipeline tiền xử lý

* Chia tập huấn luyện và tập kiểm tra theo tỷ lệ **80% / 20%** (`test_size=0.2`, `random_state=42`) bằng `StratifiedShuffleSplit` theo `deposit` để giữ nguyên tỷ lệ lớp (~52,6% `no` / ~47,4% `yes`).


* Xây dựng `ColumnTransformer`: chuẩn hóa 7 biến số (`age`, `balance`, `day`, `duration`, `campaign`, `pdays`, `previous`) bằng `StandardScaler()` và mã hóa 9 biến phân loại (`job`, `marital`, `education`, `default`, `housing`, `loan`, `contact`, `month`, `poutcome`) bằng `OneHotEncoder(handle_unknown="ignore")`, tạo ra **51 đặc trưng** sau mã hóa (`X_train`: `(8929, 51)`, `X_test`: `(2233, 51)`).


* Mã hóa biến mục tiêu `deposit` bằng `LabelEncoder` (`no -> 0`, `yes -> 1`).



### Bước 3.2: Huấn luyện và tối ưu siêu tham số bằng `GridSearchCV` (5-fold CV)

* Khảo sát 4 thuật toán: *Logistic Regression*, *Decision Tree*, *Random Forest* và *Gradient Boosting*. Ở lần chạy thô ban đầu, *Decision Tree* và *Random Forest* đạt `train_score` gần/bằng 1.0 (dấu hiệu dễ *overfitting*), trong khi *Gradient Boosting* (~0.855) và *Logistic Regression* (~0.827) ổn định hơn.


* Dùng `GridSearchCV` với `cv=5`, đánh giá trên `F1` và `accuracy`, chọn `refit="F1"` để tìm cấu hình tốt nhất.


* **Mô hình tốt nhất trên CV:** *Gradient Boosting* đạt **Best CV F1 = 0.848244** và **Best CV Accuracy = 0.852951** với bộ siêu tham số tối ưu: `learning_rate = 0.1`, `max_depth = 3`, `n_estimators = 200`, `subsample = 0.8`.



### Bước 3.3: Đánh giá mô hình trên tập kiểm tra (Test Set)

| Mô hình | Accuracy | Precision | Recall | F1-score | ROC-AUC |
| --- | --- | --- | --- | --- | --- |
| **Gradient Boosting** | **0.860725** | **0.837398** | 0.876181 | **0.856351** | **0.927749** |
| **Random Forest** | 0.856247 | 0.822397 | **0.888469** | 0.854157 | 0.920414 |
| **Logistic Regression** | 0.828034 | 0.817326 | 0.820416 | 0.818868 | 0.906192 |
| **Decision Tree** | 0.823108 | 0.790535 | 0.852552 | 0.820373 | 0.881550


* **Ma trận nhầm lẫn của Gradient Boosting (2.233 mẫu test):** `TN = 995`, `FP = 180`, `FN = 131`, `TP = 927`; cân bằng tốt giữa lớp `0` (Precision 0.88, Recall 0.85, F1 0.86) và lớp `1` (Precision 0.84, Recall 0.88, F1 0.86), đồng thời kết quả *Test* bám sát *CV* cho thấy khả năng tổng quát hóa tốt.



### Bước 3.4: Giải thích mô hình bằng SHAP

* Áp dụng `TreeExplainer` cho mô hình *Gradient Boosting* trên không gian 51 đặc trưng đã tiền xử lý.


* **Mức đặc trưng sau mã hóa:** `num__duration` (`mean_abs_shap = 1.387136`) đứng đầu vượt trội, kéo dự đoán lên lớp dương khi giá trị cao; `cat__contact_unknown` (`0.322504`) thường kéo dự đoán về phía âm; `cat__poutcome_success` (`0.218584`) đẩy dự đoán theo hướng dương.


* **Sau khi gom nhóm về biến gốc:** Tổng hợp trị tuyệt đối SHAP theo biến gốc cho thấy `duration` đứng đầu, tiếp theo là `month` (~0.779), `contact` (~0.404), `poutcome` (~0.241), `housing` (~0.240), `age` (~0.193), `pdays` (~0.166), `day` (~0.162), `balance` (~0.159) và `campaign` (~0.148).


* **Mức cá thể:** Biểu đồ *Waterfall plot* minh họa cách từng đặc trưng cộng dồn đẩy điểm dự đoán của một quan sát cụ thể lên/xuống so với giá trị kỳ vọng E[f(X)]



---

## 🌐 4. Triển khai mô hình trên giao diện web (Streamlit)

* Lưu toàn bộ *pipeline* tốt nhất (`ColumnTransformer` + `GradientBoostingClassifier`) thành tệp `best_model.pkl` bằng `joblib.dump(best_model, "best_model.pkl")`.


* Xây dựng ứng dụng web bằng **Streamlit** (`app.py`), nạp `best_model.pkl`, cung cấp biểu mẫu nhập liệu các thông tin của khách hàng (tuổi, nghề nghiệp, tình trạng hôn nhân, trình độ học vấn, nợ xấu, vay mua nhà, vay cá nhân, số dư, kênh liên hệ, tháng/ngày, thời lượng, số lần gọi, `pdays`, `previous`, `poutcome`).


* Khi bấm **Dự đoán**, hệ thống hiển thị **Xác suất đăng ký** (ví dụ: `76.49%`), **Nhãn dự đoán** (`1 - yes`), phân loại (**Có khả năng đăng ký**) và gợi ý hành động ưu tiên tiếp cận trong chiến dịch marketing.



---

## 📂 Cấu trúc dự án

```text
├── data/                    # Bộ dữ liệu Bank Marketing Dataset (11.162 dòng, 17 biến)
├── notebooks/               # Notebook EDA, phân cụm K-Prototypes, huấn luyện/tuning mô hình & SHAP
├── dashboards/              # Dashboard trực quan hóa (Overview, Clients, Campaign)
├── best_model.pkl           # Pipeline mô hình Gradient Boosting tối ưu đã lưu bằng joblib
├── app.py                   # Ứng dụng giao diện web dự đoán bằng Streamlit

```

* **Video demo hệ thống:** [Google Drive](https://drive.google.com/file/d/1hQZKmeEGNT7BQWpk1RFMS-NDsTt6HAL7/view)

