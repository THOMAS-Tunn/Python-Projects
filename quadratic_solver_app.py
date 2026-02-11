"""Ứng dụng giải phương trình bậc hai: ax^2 + bx + c = 0.

Chạy file và nhập a, b, c để nhận kết quả nghiệm.
"""

from __future__ import annotations

import cmath


def parse_float(prompt: str) -> float:
    """Yêu cầu người dùng nhập số thực, lặp lại tới khi hợp lệ."""
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("⚠️  Giá trị không hợp lệ. Vui lòng nhập một số (ví dụ: 2, -3.5, 0).")


def format_number(value: complex, precision: int = 10) -> str:
    """Định dạng đẹp cho số thực/phức, tránh hiển thị sai số rất nhỏ."""
    real = 0.0 if abs(value.real) < 1e-12 else value.real
    imag = 0.0 if abs(value.imag) < 1e-12 else value.imag

    if imag == 0.0:
        return f"{real:.{precision}g}"

    sign = "+" if imag >= 0 else "-"
    return f"{real:.{precision}g} {sign} {abs(imag):.{precision}g}i"


def solve_quadratic(a: float, b: float, c: float) -> tuple[str, list[complex]]:
    """Giải phương trình ax^2 + bx + c = 0.

    Trả về mô tả trường hợp và danh sách nghiệm (nếu có).
    """
    if a == 0:
        if b == 0:
            if c == 0:
                return "Vô số nghiệm", []
            return "Vô nghiệm", []
        x = -c / b
        return "Phương trình bậc nhất", [complex(x, 0)]

    delta = b**2 - 4 * a * c

    if delta > 0:
        sqrt_delta = delta**0.5
        x1 = (-b + sqrt_delta) / (2 * a)
        x2 = (-b - sqrt_delta) / (2 * a)
        return "Hai nghiệm thực phân biệt", [complex(x1, 0), complex(x2, 0)]

    if delta == 0:
        x = -b / (2 * a)
        return "Nghiệm kép", [complex(x, 0)]

    sqrt_delta = cmath.sqrt(delta)
    x1 = (-b + sqrt_delta) / (2 * a)
    x2 = (-b - sqrt_delta) / (2 * a)
    return "Hai nghiệm phức liên hợp", [x1, x2]


def run_app() -> None:
    print("=" * 54)
    print("      ỨNG DỤNG GIẢI PHƯƠNG TRÌNH ax² + bx + c = 0")
    print("=" * 54)

    while True:
        print("\nNhập hệ số:")
        a = parse_float("  a = ")
        b = parse_float("  b = ")
        c = parse_float("  c = ")

        case, roots = solve_quadratic(a, b, c)

        print("\nKết quả:")
        print(f"  Trường hợp: {case}")

        if case == "Vô số nghiệm":
            print("  Mọi số thực đều là nghiệm.")
        elif case == "Vô nghiệm":
            print("  Không tồn tại nghiệm.")
        elif case == "Phương trình bậc nhất":
            print(f"  x = {format_number(roots[0])}")
        elif case == "Nghiệm kép":
            print(f"  x1 = x2 = {format_number(roots[0])}")
        else:
            for idx, root in enumerate(roots, start=1):
                print(f"  x{idx} = {format_number(root)}")

        again = input("\nBạn muốn giải tiếp? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("\nCảm ơn bạn đã dùng ứng dụng. Chúc bạn học tốt! ✨")
            break


if __name__ == "__main__":
    run_app()
