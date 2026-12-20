"""Tải dữ liệu ngoại hành tinh từ NASA Exoplanet Archive.

Dùng bảng "Planetary Systems Composite Parameters" (pscomppars): mỗi hành tinh
đã được xác nhận có đúng một dòng, với các thông số tốt nhất hiện có.

Chạy:  python src/fetch_data.py
Kết quả: data/exoplanets.csv
"""

from datetime import date
from pathlib import Path

import requests

TAP_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"

COLUMNS = [
    "pl_name",          # tên hành tinh
    "hostname",         # tên ngôi sao chủ
    "disc_year",        # năm phát hiện
    "discoverymethod",  # phương pháp phát hiện
    "pl_orbper",        # chu kỳ quỹ đạo (ngày)
    "pl_rade",          # bán kính (bán kính Trái Đất)
    "pl_bmasse",        # khối lượng (khối lượng Trái Đất)
    "pl_insol",         # năng lượng nhận từ sao (so với Trái Đất)
    "pl_eqt",           # nhiệt độ cân bằng (K)
    "sy_dist",          # khoảng cách tới Hệ Mặt Trời (parsec)
    "st_teff",          # nhiệt độ bề mặt của sao (K)
]

OUTPUT = Path(__file__).resolve().parent.parent / "data" / "exoplanets.csv"


def main() -> None:
    query = f"select {', '.join(COLUMNS)} from pscomppars"
    print("Đang tải dữ liệu từ NASA Exoplanet Archive...")
    response = requests.get(TAP_URL, params={"query": query, "format": "csv"}, timeout=120)
    response.raise_for_status()

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(response.content)

    rows = response.text.count("\n") - 1
    print(f"Đã lưu {rows} hành tinh vào {OUTPUT} (ngày tải: {date.today()})")


if __name__ == "__main__":
    main()
