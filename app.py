import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# 1. TẠO DATAFRAME
# =========================
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [9.0, 8.5, 7.0, 9.5, 8.0, 7.5, 8.5, 6.5, 8.0, 9.0],
    "Giua_ky":    [8.0, 7.5, 8.0, 8.5, 7.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    "Cuoi_ky":    [8.5, 8.0, 7.5, 9.0, 7.5, 7.0, 8.5, 7.0, 8.0, 9.0],
}
df = pd.DataFrame(data)

# =========================
# 2. TÍNH ĐIỂM TỔNG KẾT
# =========================
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# =========================
# 3. XẾP LOẠI SINH VIÊN
# =========================
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# =========================
# 4. THỐNG KÊ
# =========================
diem_trung_binh = df["Tong_ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()

# =========================
# 5. WEB APP STREAMLIT
# =========================
st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="🎓", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm, tính điểm tổng kết và xếp loại sinh viên.")

st.subheader("Bảng điểm 10 sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại",
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

st.subheader("Thống kê kết quả học tập")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{diem_trung_binh:.2f}")
c2.metric("Điểm cao nhất", f'{sinh_vien_cao_nhat["Tong_ket"]:.2f}')
c3.metric("Điểm thấp nhất", f'{sinh_vien_thap_nhat["Tong_ket"]:.2f}')
c4.metric("Số sinh viên đạt (≥ 5)", f"{so_sinh_vien_dat}/10")

st.write(
    f'**Sinh viên cao nhất:** {sinh_vien_cao_nhat["Ho_ten"]} '
    f'({sinh_vien_cao_nhat["Tong_ket"]:.2f} điểm)'
)
st.write(
    f'**Sinh viên thấp nhất:** {sinh_vien_thap_nhat["Ho_ten"]} '
    f'({sinh_vien_thap_nhat["Tong_ket"]:.2f} điểm)'
)

st.subheader("Tra cứu điểm theo sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_chon].iloc[0]
a, b, c, d, e = st.columns(5)
a.metric("Chuyên cần", f'{sv["Chuyen_can"]:.1f}')
b.metric("Giữa kỳ", f'{sv["Giua_ky"]:.1f}')
c.metric("Cuối kỳ", f'{sv["Cuoi_ky"]:.1f}')
d.metric("Tổng kết", f'{sv["Tong_ket"]:.2f}')
e.metric("Xếp loại", sv["Xep_loai"])

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.4)
plt.xticks(rotation=0)
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Thay thông tin bên dưới bằng họ tên và MSSV thật của người thực hiện.
st.markdown("---")
st.caption("Người thực hiện: [NHẬP HỌ VÀ TÊN] | MSSV: [NHẬP MSSV]")
