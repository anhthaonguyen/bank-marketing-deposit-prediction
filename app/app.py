import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="Dự đoán khả năng đăng ký tiền gửi có kỳ hạn",
    page_icon="🏦",
    layout="wide"
)

MODEL_PATH = Path("best_model.pkl")
THRESHOLD = 0.5

JOB_OPTIONS = [
    "admin.", "blue-collar", "entrepreneur", "housemaid", "management",
    "retired", "self-employed", "services", "student", "technician",
    "unemployed", "unknown"
]

MARITAL_OPTIONS = ["divorced", "married", "single", "unknown"]
EDUCATION_OPTIONS = ["primary", "secondary", "tertiary", "unknown"]
YES_NO_UNKNOWN = ["yes", "no", "unknown"]
CONTACT_OPTIONS = ["cellular", "telephone", "unknown"]
MONTH_OPTIONS = [
    "jan", "feb", "mar", "apr", "may", "jun",
    "jul", "aug", "sep", "oct", "nov", "dec"
]
POUTCOME_OPTIONS = ["failure", "other", "success", "unknown"]


@st.cache_resource
def load_model(model_path: Path):
    if not model_path.exists():
        return None
    return joblib.load(model_path)


def make_input_dataframe(
    age: int,
    job: str,
    marital: str,
    education: str,
    default: str,
    housing: str,
    loan: str,
    balance: int,
    day: int,
    contact: str,
    month: str,
    duration: int,
    campaign: int,
    pdays: int,
    previous: int,
    poutcome: str,
) -> pd.DataFrame:
    data = {
        "age": [age],
        "job": [job],
        "marital": [marital],
        "education": [education],
        "default": [default],
        "housing": [housing],
        "loan": [loan],
        "balance": [balance],
        "day": [day],
        "contact": [contact],
        "month": [month],
        "duration": [duration],
        "campaign": [campaign],
        "pdays": [pdays],
        "previous": [previous],
        "poutcome": [poutcome],
    }
    return pd.DataFrame(data)


def classify_probability(prob: float) -> tuple[str, str]:
    if prob >= 0.7:
        return "Khả năng cao", "✅"
    if prob >= 0.4:
        return "Khả năng trung bình", "🟡"
    return "Khả năng thấp", "❌"


def show_prediction_result(prob_yes: float):
    label, icon = classify_probability(prob_yes)
    pred_text = "Có khả năng đăng ký" if prob_yes >= THRESHOLD else "Khả năng không đăng ký cao hơn"

    st.subheader("Kết quả dự đoán")
    st.metric("Xác suất đăng ký", f"{prob_yes:.2%}")
    st.metric("Phân loại", pred_text)

    st.progress(float(prob_yes))
    st.info(f"{icon} Mức đánh giá: **{label}**")

    if prob_yes >= 0.7:
        st.success("Nên ưu tiên tiếp cận nhóm khách hàng này trong chiến dịch marketing.")
    elif prob_yes >= 0.4:
        st.warning("Có thể tiếp cận, nhưng nên kết hợp thêm tiêu chí lọc khách hàng.")
    else:
        st.error("Không nên ưu tiên nhóm khách hàng này nếu nguồn lực marketing hạn chế.")


def main():
    st.title("🏦 Dự đoán khả năng khách hàng đăng ký tiền gửi có kỳ hạn")
    st.caption("Ứng dụng Streamlit cho đề tài Bank Marketing")

    model = load_model(MODEL_PATH)

    if model is None:
        st.error(
            "Không tìm thấy file `best_model.pkl`. Hãy export model từ notebook rồi đặt cùng thư mục với `app.py`."
        )
        with st.expander("Cách export model từ notebook"):
            st.code(
                """
import joblib
joblib.dump(best_model, "best_model.pkl")
                """.strip(),
                language="python"
            )
        st.stop()

    left_col, right_col = st.columns([1.2, 1])

    with left_col:
        st.subheader("Nhập thông tin khách hàng")

        with st.form("prediction_form"):
            age = st.number_input("Tuổi", min_value=18, max_value=100, value=35, step=1)
            job = st.selectbox("Nghề nghiệp", JOB_OPTIONS, index=9)
            marital = st.selectbox("Tình trạng hôn nhân", MARITAL_OPTIONS, index=1)
            education = st.selectbox("Trình độ học vấn", EDUCATION_OPTIONS, index=1)
            default = st.selectbox("Có nợ xấu không", YES_NO_UNKNOWN, index=1)
            housing = st.selectbox("Có vay mua nhà không", YES_NO_UNKNOWN, index=1)
            loan = st.selectbox("Có vay cá nhân không", YES_NO_UNKNOWN, index=1)
            balance = st.number_input("Số dư tài khoản", min_value=-10000, max_value=200000, value=1500, step=100)
            day = st.number_input("Ngày liên hệ gần nhất", min_value=1, max_value=31, value=15, step=1)
            contact = st.selectbox("Hình thức liên hệ", CONTACT_OPTIONS, index=0)
            month = st.selectbox("Tháng liên hệ", MONTH_OPTIONS, index=4)
            duration = st.number_input(
                "Thời lượng cuộc gọi gần nhất (giây)",
                min_value=0,
                max_value=5000,
                value=180,
                step=10,
                help="Notebook của bạn đang huấn luyện model có dùng biến duration."
            )
            campaign = st.number_input("Số lần liên hệ trong chiến dịch hiện tại", min_value=1, max_value=100, value=2, step=1)
            pdays = st.number_input("Số ngày từ lần liên hệ trước", min_value=-1, max_value=999, value=999, step=1)
            previous = st.number_input("Số lần liên hệ trước đây", min_value=0, max_value=100, value=0, step=1)
            poutcome = st.selectbox("Kết quả chiến dịch trước", POUTCOME_OPTIONS, index=3)

            submitted = st.form_submit_button("Dự đoán", use_container_width=True)


    if submitted:
        input_df = make_input_dataframe(
            age=age,
            job=job,
            marital=marital,
            education=education,
            default=default,
            housing=housing,
            loan=loan,
            balance=balance,
            day=day,
            contact=contact,
            month=month,
            duration=duration,
            campaign=campaign,
            pdays=pdays,
            previous=previous,
            poutcome=poutcome,
        )

        try:
            prob_yes = float(model.predict_proba(input_df)[0][1])
            prediction = model.predict(input_df)[0]

            st.divider()
            result_col_1, result_col_2 = st.columns([1, 1])

            with result_col_1:
                show_prediction_result(prob_yes)

            with result_col_2:
                st.subheader("Dữ liệu đầu vào")
                st.dataframe(input_df, use_container_width=True)
                st.subheader("Nhãn dự đoán")
                st.write("`1 - yes`" if int(prediction) == 1 else "`0 - no`")

        except Exception as e:
            st.exception(e)
            st.warning(
                "Có thể file model không khớp với cấu trúc dữ liệu đầu vào. Hãy kiểm tra lại đúng tên cột khi train model."
            )


if __name__ == "__main__":
    main()
