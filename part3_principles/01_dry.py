# Part 3 — Nguyên lý chung để viết code tốt
# Demo: DRY — Don't Repeat Yourself (Slide 24)

# ─── Vi phạm DRY ─────────────────────────────────────────────────────────────
# Quán cafe tính tiền 3 loại đồ uống — logic giảm giá bị lặp y chang


def tinh_tien_ca_phe_bad(so_luong: int, giam_gia: float) -> float:
    gia_goc = 25_000
    gia_sau_giam = gia_goc * (1 - giam_gia)
    return gia_sau_giam * so_luong


def tinh_tien_tra_sua_bad(so_luong: int, giam_gia: float) -> float:
    gia_goc = 35_000
    gia_sau_giam = gia_goc * (1 - giam_gia)  # copy-paste từ hàm trên
    return gia_sau_giam * so_luong


def tinh_tien_nuoc_cam_bad(so_luong: int, giam_gia: float) -> float:
    gia_goc = 20_000
    gia_sau_giam = gia_goc * (1 - giam_gia)  # copy-paste lần nữa
    return gia_sau_giam * so_luong


# Vấn đề: nếu cần đổi cách tính (ví dụ: làm tròn, thêm thuế VAT)
# → phải sửa CẢ 3 hàm, dễ quên, dễ sót


# ─── Tuân thủ DRY ─────────────────────────────────────────────────────────────
# Bước 1: Tách logic lặp thành 1 hàm chung

GIA_MENU: dict[str, float] = {
    "ca_phe": 25_000,
    "tra_sua": 35_000,
    "nuoc_cam": 20_000,
}


def tinh_tien(gia_goc: float, so_luong: int, giam_gia: float) -> float:
    """Tính tiền sau giảm giá.

    Args:
        gia_goc: Giá gốc 1 món (VND).
        so_luong: Số lượng order.
        giam_gia: Tỉ lệ giảm giá (0.0 → 1.0).

    Returns:
        Tổng tiền sau giảm giá.
    """
    return gia_goc * (1 - giam_gia) * so_luong


# Bước 2: Dùng dict + hàm chung → thêm món mới chỉ cần thêm 1 dòng vào GIA_MENU


def tinh_tien_mon(ten_mon: str, so_luong: int, giam_gia: float = 0.0) -> float:
    """Tính tiền theo tên món trong menu.

    Args:
        ten_mon: Tên món (xem GIA_MENU).
        so_luong: Số lượng order.
        giam_gia: Tỉ lệ giảm giá, mặc định 0.

    Returns:
        Tổng tiền sau giảm giá.

    Raises:
        ValueError: Nếu tên món không có trong menu.
    """
    if ten_mon not in GIA_MENU:
        raise ValueError(f"Không có món '{ten_mon}' trong menu.")
    return tinh_tien(GIA_MENU[ten_mon], so_luong, giam_gia)


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== BAD: logic tính tiền bị lặp lại ===")
    print(f"Cà phê x2, giảm 10%: {tinh_tien_ca_phe_bad(2, 0.1):,.0f} VND")
    print(f"Trà sữa x1, giảm 10%: {tinh_tien_tra_sua_bad(1, 0.1):,.0f} VND")
    print(f"Nước cam x3, giảm 10%: {tinh_tien_nuoc_cam_bad(3, 0.1):,.0f} VND")

    print("\n=== GOOD: DRY — 1 hàm dùng chung ===")
    print(f"Cà phê x2, giảm 10%: {tinh_tien_mon('ca_phe', 2, 0.1):,.0f} VND")
    print(f"Trà sữa x1, giảm 10%: {tinh_tien_mon('tra_sua', 1, 0.1):,.0f} VND")
    print(f"Nước cam x3, giảm 10%: {tinh_tien_mon('nuoc_cam', 3, 0.1):,.0f} VND")

    print("\nThêm món mới: chỉ cần thêm vào GIA_MENU")
    GIA_MENU["sinh_to"] = 45_000
    print(f"Sinh tố x2, không giảm: {tinh_tien_mon('sinh_to', 2):,.0f} VND")
