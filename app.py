import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

ds = [
    ["Trần Anh Thơ", 4, 6, 8],
    ["Nguyễn Thị Thanh Thúy", 9, 9, 10],
    ["Trần Mỹ Duyên", 3, 2, 5],
    ["Huỳnh Phúc Khang", 8, 8, 7],
    ["Trần Kha Thi", 9, 9, 9.6],
    ["Võ Thị Huỳnh Như", 4.5, 6, 8],
    ["Đặng Bảo Nghi", 1, 1, 1],
    ["Nguyễn Ngọc Thảo Nguyên", 4.9, 9, 3.5],
    ["Lê Dương Phúc", 10, 10, 10],
    ["Chung Hoàng Thanh Ngân", 8, 9, 10],
]

df = pd.DataFrame(
    ds,
    columns=["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ"]
)

df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

dtb = round(df["Tổng kết"].mean(), 2)
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", dtb)
c2.metric("Cao nhất", f"{sv_max['Họ tên']} ({sv_max['Tổng kết']})")
c3.metric("Thấp nhất", f"{sv_min['Họ tên']} ({sv_min['Tổng kết']})")
c4.metric("Số sinh viên đạt", so_dat)

st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Họ tên"].tolist())
sv = df[df["Họ tên"] == ten_chon].iloc[0]

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Chuyên cần", sv["Chuyên cần"])
col2.metric("Giữa kỳ", sv["Giữa kỳ"])
col3.metric("Cuối kỳ", sv["Cuối kỳ"])
col4.metric("Điểm tổng kết", sv["Tổng kết"])
col5.metric("Xếp loại", sv["Xếp loại"])

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.bar(df["Họ tên"], df["Tổng kết"])
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)

st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 32px;'>"
    "Người tạo ứng dụng: Họ và tên sinh viên: Lê Dương Tuyết Nhi — MSSV: 082308005237"
    "</p>",
    unsafe_allow_html=True,
)
