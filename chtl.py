import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# --- CẤU HÌNH TRANG ---
st.set_page_config(
    page_title="Hệ thống Quản lý Cửa hàng Tiện lợi 24/7",
    page_icon="🏪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS (GIAO DIỆN CHUYÊN NGHIỆP) ---
st.markdown("""
    <style>
    /* Font chữ hiện đại */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Sidebar màu Navy đậm (#001f3f) */
    [data-testid="stSidebar"] {
        background-color: #001f3f;
        color: white;
    }
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    /* Tùy chỉnh các thẻ (Cards) */
    .stCard {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        border: 1px solid #f0f0f0;
        margin-bottom: 20px;
        color: #333;
    }
    
    /* Tiêu đề phân hệ */
    .module-title {
        color: #001f3f;
        font-weight: 700;
        font-size: 26px;
        margin-bottom: 25px;
        border-left: 6px solid #001f3f;
        padding-left: 15px;
    }

    /* Nút bấm */
    .stButton>button {
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    /* Ẩn các thành phần mặc định để nhìn chuyên nghiệp hơn */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Định dạng số liệu Dashboard */
    .stat-value {
        font-size: 24px;
        font-weight: 800;
        color: #001f3f;
    }
    .stat-label {
        font-size: 14px;
        color: #666;
    }
    </style>
    """, unsafe_allow_html=True)

# --- KHỞI TẠO DỮ LIỆU (SESSION STATE) ---
if 'data_initialized' not in st.session_state:
    st.session_state.data_initialized = True
    
    # Danh sách sản phẩm mẫu
    st.session_state.products = [
        {"id": "P001", "name": "Sữa tươi Vinamilk 1L", "category": "Thực phẩm", "price": 35000, "stock": 45, "expiry": "2026-05-10"},
        {"id": "P002", "name": "Bánh mì sandwich", "category": "Thực phẩm", "price": 22000, "stock": 12, "expiry": "2026-04-20"},
        {"id": "P003", "name": "Nước khoáng Lavie", "category": "Đồ uống", "price": 5000, "stock": 80, "expiry": "2027-01-15"},
        {"id": "P004", "name": "Mì ly Hảo Hảo", "category": "Thực phẩm", "price": 8500, "stock": 150, "expiry": "2026-10-05"},
        {"id": "P005", "name": "Snack khoai tây", "category": "Thực phẩm", "price": 15000, "stock": 30, "expiry": "2026-08-12"}
    ]
    
    # Danh sách nhân viên
    st.session_state.employees = [
        {"id": "E001", "name": "Nguyễn Văn Quản", "role": "Quản lý", "attendance": 24},
        {"id": "E002", "name": "Trần Thị Ngân", "role": "Thu ngân", "attendance": 22},
        {"id": "E003", "name": "Lê Văn Kho", "role": "Nhân viên kho", "attendance": 20}
    ]
    
    # Khách hàng
    st.session_state.customers = [
        {"id": "C001", "name": "Khách vãng lai", "points": 0},
        {"id": "C002", "name": "Phạm Minh Hoàng", "points": 150}
    ]
    
    # Giỏ hàng & Đơn hàng
    st.session_state.cart = []
    st.session_state.orders = []

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("<h2 style='text-align: center;'>🏪 CVS ADMIN</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; opacity: 0.7;'>Hệ thống Quản lý 24/7</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    menu = {
        "🌐 Dashboard": "dashboard",
        "🛒 Bán hàng (POS)": "pos",
        "📦 Quản lý Kho": "inventory",
        "🏷️ Sản phẩm": "products",
        "👥 Khách hàng": "customers",
        "⚙️ Hệ thống & Nhân sự": "system"
    }
    
    choice = st.radio("DANH MỤC CHỨC NĂNG", list(menu.keys()))
    active_tab = menu[choice]
    
    st.markdown("---")
    st.write("📅 Hôm nay:", datetime.now().strftime("%d/%m/%Y"))
    st.write("👤 User: Admin")

# --- PHÂN HỆ 1: DASHBOARD ---
if active_tab == "dashboard":
    st.markdown("<div class='module-title'>🌐 Dashboard - Tổng quan hệ thống</div>", unsafe_allow_html=True)
    
    # Chỉ số nhanh
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"<div class='stCard'><p class='stat-label'>Doanh thu ngày</p><p class='stat-value'>4.500.000đ</p></div>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div class='stCard'><p class='stat-label'>Đơn hàng mới</p><p class='stat-value'>{len(st.session_state.orders)}</p></div>", unsafe_allow_html=True)
    with col3:
        st.markdown(f"<div class='stCard'><p class='stat-label'>Sản phẩm sắp hết</p><p class='stat-value'>3</p></div>", unsafe_allow_html=True)
    with col4:
        st.markdown(f"<div class='stCard'><p class='stat-label'>Nhân viên trực</p><p class='stat-value'>2</p></div>", unsafe_allow_html=True)

    # Biểu đồ doanh thu
    st.markdown("<div class='stCard'>", unsafe_allow_html=True)
    st.subheader("📈 Biểu đồ Doanh thu Tuần")
    chart_data = pd.DataFrame({
        'Ngày': ['Thứ 2', 'Thứ 3', 'Thứ 4', 'Thứ 5', 'Thứ 6', 'Thứ 7', 'Chủ nhật'],
        'Doanh thu (VNĐ)': [3200000, 4500000, 3800000, 5200000, 4900000, 7500000, 8200000]
    })
    st.area_chart(chart_data.set_index('Ngày'), color="#001f3f")
    st.markdown("</div>", unsafe_allow_html=True)

# --- PHÂN HỆ 2: BÁN HÀNG (POS) ---
elif active_tab == "pos":
    st.markdown("<div class='module-title'>🛒 Màn hình Bán hàng (POS)</div>", unsafe_allow_html=True)
    
    pos_col1, pos_col2 = st.columns([2, 1])
    
    with pos_col1:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        st.subheader("Danh sách sản phẩm")
        
        # Tìm kiếm
        search = st.text_input("🔍 Tìm sản phẩm...", placeholder="Nhập tên sản phẩm")
        
        # Hiển thị bảng chọn sản phẩm
        df_p = pd.DataFrame(st.session_state.products)
        if search:
            df_p = df_p[df_p['name'].str.contains(search, case=False)]
        
        for _, p in df_p.iterrows():
            c1, c2, c3 = st.columns([3, 1, 1])
            c1.write(f"**{p['name']}** ({p['id']})")
            c2.write(f"{p['price']:,}đ")
            if c3.button("Thêm ➕", key=f"btn_{p['id']}"):
                st.session_state.cart.append(p)
                st.toast(f"Đã thêm {p['name']} vào giỏ")
        st.markdown("</div>", unsafe_allow_html=True)

    with pos_col2:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        st.subheader("📋 Giỏ hàng")
        
        if not st.session_state.cart:
            st.info("Giỏ hàng trống")
            total = 0
        else:
            total = 0
            for idx, item in enumerate(st.session_state.cart):
                st.write(f"- {item['name']}: {item['price']:,}đ")
                total += item['price']
            
            st.markdown("---")
            st.markdown(f"### Tổng cộng: <span style='color:red;'>{total:,}đ</span>", unsafe_allow_html=True)
            
            if st.button("Thanh toán & In hóa đơn 🧾", type="primary", use_container_width=True):
                new_order = {"id": f"ORD{random.randint(1000, 9999)}", "total": total, "date": datetime.now()}
                st.session_state.orders.append(new_order)
                st.session_state.cart = []
                st.success(f"Thanh toán thành công! Mã đơn: {new_order['id']}")
                st.balloons()
            
            if st.button("Hủy giỏ hàng", use_container_width=True):
                st.session_state.cart = []
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

# --- PHÂN HỆ 3: QUẢN LÝ KHO ---
elif active_tab == "inventory":
    st.markdown("<div class='module-title'>📦 Quản lý Kho hàng</div>", unsafe_allow_html=True)
    
    col_inv1, col_inv2 = st.columns([2, 1])
    
    with col_inv1:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        st.subheader("Tồn kho hiện tại")
        df_inv = pd.DataFrame(st.session_state.products)[['id', 'name', 'stock', 'expiry']]
        df_inv.columns = ['Mã SP', 'Tên sản phẩm', 'Số lượng', 'Hạn sử dụng']
        st.dataframe(df_inv, use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_inv2:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        st.subheader("⚠️ Cảnh báo HSD")
        today = datetime.now()
        for p in st.session_state.products:
            exp_date = datetime.strptime(p['expiry'], "%Y-%m-%d")
            diff = (exp_date - today).days
            if diff < 30:
                st.error(f"**{p['name']}**\n\nSắp hết hạn ({diff} ngày nữa)")
        st.markdown("</div>", unsafe_allow_html=True)

# --- PHÂN HỆ 4: SẢN PHẨM ---
elif active_tab == "products":
    st.markdown("<div class='module-title'>🏷️ Danh mục Sản phẩm</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='stCard'>", unsafe_allow_html=True)
    st.subheader("Thêm sản phẩm mới")
    with st.form("product_form"):
        c1, c2 = st.columns(2)
        p_name = c1.text_input("Tên sản phẩm")
        p_cat = c2.selectbox("Ngành hàng", ["Thực phẩm", "Đồ uống", "Gia dụng"])
        p_price = c1.number_input("Giá bán", min_value=0, value=10000)
        p_stock = c2.number_input("Số lượng nhập", min_value=0, value=50)
        if st.form_submit_button("Lưu sản phẩm"):
            if p_name:
                new_p = {
                    "id": f"P{len(st.session_state.products)+1:03d}",
                    "name": p_name,
                    "category": p_cat,
                    "price": p_price,
                    "stock": p_stock,
                    "expiry": (datetime.now() + timedelta(days=365)).strftime("%Y-%m-%d")
                }
                st.session_state.products.append(new_p)
                st.success("Đã thêm sản phẩm thành công!")
                st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# --- PHÂN HỆ 5: KHÁCH HÀNG ---
elif active_tab == "customers":
    st.markdown("<div class='module-title'>👥 Quản lý Khách hàng</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='stCard'>", unsafe_allow_html=True)
    st.subheader("Danh sách thành viên")
    df_c = pd.DataFrame(st.session_state.customers)
    df_c.columns = ['Mã KH', 'Họ tên', 'Điểm tích lũy']
    st.table(df_c)
    st.markdown("</div>", unsafe_allow_html=True)

# --- PHÂN HỆ 6: HỆ THỐNG & NHÂN SỰ ---
elif active_tab == "system":
    st.markdown("<div class='module-title'>⚙️ Hệ thống & Nhân sự</div>", unsafe_allow_html=True)
    
    sys_col1, sys_col2 = st.columns([2, 1])
    
    with sys_col1:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        st.subheader("Bảng chấm công nhân viên")
        df_e = pd.DataFrame(st.session_state.employees)
        df_e.columns = ['Mã NV', 'Họ tên', 'Vai trò', 'Ngày công']
        st.table(df_e)
        
        if st.button("Thực hiện Chấm công hôm nay ✅"):
            for e in st.session_state.employees:
                e['attendance'] += 1
            st.success("Đã chấm công cho toàn bộ nhân viên!")
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with sys_col2:
        st.markdown("<div class='stCard'>", unsafe_allow_html=True)
        st.subheader("Quản trị hệ thống")
        if st.button("💾 Sao lưu dữ liệu (Backup)", use_container_width=True):
            st.toast("Đã sao lưu dữ liệu thành công!")
        
        if st.button("🔄 Khôi phục dữ liệu (Restore)", use_container_width=True):
            st.toast("Đã khôi phục dữ liệu về trạng thái gần nhất")
            
        st.markdown("---")
        if st.button("🚪 Đăng xuất", type="primary", use_container_width=True):
            st.warning("Đang thoát hệ thống...")
        st.markdown("</div>", unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("<p style='text-align: center; color: #9ca3af; font-size: 12px; margin-top: 50px;'>© 2026 Convenience Store Management System - Project Demo</p>", unsafe_allow_html=True)
