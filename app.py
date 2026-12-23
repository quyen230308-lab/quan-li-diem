import streamlit as st
import matplotlib.pyplot as plt
#1. Tạo DataFrame
import pandas as pd

df = pd.DataFrame({
    "Ho_ten": ["An","Bình","Chi","Dũng","Hà","Lan","Minh","Nam","Phúc","Trang"],
    "Chuyen_can": [9, 8, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky":    [7.5, 8, 6, 9, 7, 5.5, 8.5, 7, 7.5, 9],
    "Cuoi_ky":    [8, 8.5, 6.5, 9, 7, 6, 8.5, 7, 7.5, 9.5]
})

#2. Tính điểm tổng kết
df["Tong_ket"] = (0.2*df["Chuyen_can"] + 0.3*df["Giua_ky"] + 0.5*df["Cuoi_ky"]).round(2)

#3. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Bảng điểm
bang = df.rename(columns={"Ho_ten":"Họ tên","Chuyen_can":"Chuyên cần","Giua_ky":"Giữa kỳ",
                          "Cuoi_ky":"Cuối kỳ","Tong_ket":"Tổng kết","Xep_loai":"Xếp loại"})
st.subheader("Bảng điểm")
st.dataframe(bang, hide_index=True)

# Thống kê
cao = df.loc[df["Tong_ket"].idxmax()]
thap = df.loc[df["Tong_ket"].idxmin()]
st.subheader("Thống kê")
c1, c2 = st.columns(2)
c1.metric("Điểm trung bình lớp", f"{df['Tong_ket'].mean():.2f}")
c2.metric("Số sinh viên đạt", f"{(df['Tong_ket'] >= 5).sum()}/{len(df)}")
st.success(f"Cao nhất: {cao['Ho_ten']} - {cao['Tong_ket']} điểm")
st.warning(f"Thấp nhất: {thap['Ho_ten']} - {thap['Tong_ket']} điểm")

# Chọn sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
st.write(f"Chuyên cần: {sv['Chuyen_can']}")
st.write(f"Giữa kỳ: {sv['Giua_ky']}")
st.write(f"Cuối kỳ: {sv['Cuoi_ky']}")
st.write(f"Điểm tổng kết: {sv['Tong_ket']}")
st.write(f"Xếp loại: {sv['Xep_loai']}")

# Biểu đồ
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
cot = ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.bar_label(cot)
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm")
ax.set_ylim(0, 10)
st.pyplot(fig)

# Thông tin người tạo
st.caption("Người tạo: Trần Khánh Quyên - MSSV: 051308012715")
