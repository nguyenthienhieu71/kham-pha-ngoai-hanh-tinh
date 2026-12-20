"""Phân tích dữ liệu ngoại hành tinh và vẽ biểu đồ.

Chạy:  python src/analyze.py   (cần chạy fetch_data.py trước)
Kết quả: các biểu đồ trong figures/ và bảng xếp hạng trong figures/top_earth_like.csv
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # vẽ ra file, không cần mở cửa sổ
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "exoplanets.csv"
FIGURES = ROOT / "figures"

PARSEC_TO_LIGHT_YEARS = 3.2616

# Vùng có thể sống (habitable zone) ước lượng đơn giản theo năng lượng nhận
# được từ sao, tính theo đơn vị Trái Đất (S⊕). Trái Đất = 1.
HZ_INNER, HZ_OUTER = 1.1, 0.35

METHOD_VI = {
    "Transit": "Quá cảnh",
    "Radial Velocity": "Vận tốc xuyên tâm",
    "Microlensing": "Vi thấu kính hấp dẫn",
    "Imaging": "Chụp ảnh trực tiếp",
}

plt.rcParams.update({
    "figure.dpi": 120,
    "savefig.dpi": 150,
    "savefig.bbox": "tight",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "font.size": 10,
})

COLORS = ["#2b6cb0", "#dd6b20", "#38a169", "#805ad5", "#a0aec0"]


def load() -> pd.DataFrame:
    if not DATA.exists():
        raise SystemExit("Chưa có dữ liệu. Hãy chạy: python src/fetch_data.py")
    df = pd.read_csv(DATA)
    df["method"] = df["discoverymethod"].map(METHOD_VI).fillna("Khác")
    df["dist_ly"] = df["sy_dist"] * PARSEC_TO_LIGHT_YEARS
    return df


def earth_similarity(radius: pd.Series, flux: pd.Series) -> pd.Series:
    """Chỉ số tương đồng Trái Đất (ESI), từ 0 đến 1; Trái Đất = 1.

    Dùng công thức rút gọn theo bán kính và năng lượng nhận từ sao
    (Schulze-Makuch và cộng sự, 2011).
    """
    r_term = ((radius - 1) / (radius + 1)) ** 2
    s_term = ((flux - 1) / (flux + 1)) ** 2
    return 1 - np.sqrt(0.5 * (r_term + s_term))


def method_order(df: pd.DataFrame) -> list[str]:
    order = [m for m in df["method"].value_counts().index if m != "Khác"]
    return order + ["Khác"]


def plot_discoveries(df: pd.DataFrame) -> None:
    counts = (
        df.dropna(subset=["disc_year"])
        .groupby(["disc_year", "method"]).size()
        .unstack(fill_value=0)
        .reindex(columns=method_order(df), fill_value=0)
    )
    counts.index = counts.index.astype(int)

    fig, ax = plt.subplots(figsize=(10, 5))
    bottom = np.zeros(len(counts))
    for color, method in zip(COLORS, counts.columns):
        ax.bar(counts.index, counts[method], bottom=bottom, color=color, label=method, width=0.85)
        bottom += counts[method].to_numpy()

    peak_year = int(counts.sum(axis=1).idxmax())
    ax.annotate(
        f"{peak_year}: Kepler công bố\nhàng loạt hành tinh",
        xy=(peak_year, counts.sum(axis=1).max()),
        xytext=(peak_year - 14, counts.sum(axis=1).max() * 0.85),
        arrowprops={"arrowstyle": "->", "color": "#4a5568"},
    )
    ax.set_title("Số ngoại hành tinh được phát hiện mỗi năm, theo phương pháp")
    ax.set_xlabel("Năm")
    ax.set_ylabel("Số hành tinh")
    ax.legend(frameon=False)
    fig.savefig(FIGURES / "1_phat_hien_theo_nam.png")
    plt.close(fig)


def plot_mass_period(df: pd.DataFrame) -> None:
    data = df.dropna(subset=["pl_orbper", "pl_bmasse"])
    fig, ax = plt.subplots(figsize=(9, 6))
    for color, method in zip(COLORS, method_order(df)):
        sub = data[data["method"] == method]
        ax.scatter(sub["pl_orbper"], sub["pl_bmasse"], s=8, alpha=0.6, color=color, label=method)

    references = {"Trái Đất": (365.25, 1), "Sao Mộc": (4333, 317.8), "Sao Hải Vương": (60190, 17.1)}
    for name, (period, mass) in references.items():
        ax.scatter(period, mass, marker="*", s=180, color="black", zorder=5)
        ax.annotate(name, (period, mass), xytext=(6, 6), textcoords="offset points", weight="bold")

    ax.annotate("\"Sao Mộc nóng\":\nto như Sao Mộc nhưng\nquay sát ngôi sao", xy=(3, 400), xytext=(0.12, 0.06),
                arrowprops={"arrowstyle": "->", "color": "#1a202c", "lw": 1.2},
                bbox={"boxstyle": "round", "fc": "white", "ec": "#a0aec0"})
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title("Khối lượng và chu kỳ quỹ đạo của các ngoại hành tinh")
    ax.set_xlabel("Chu kỳ quỹ đạo (ngày, thang log)")
    ax.set_ylabel("Khối lượng (lần Trái Đất, thang log)")
    ax.legend(frameon=False, markerscale=2)
    fig.savefig(FIGURES / "2_khoi_luong_chu_ky.png")
    plt.close(fig)


def plot_radius(df: pd.DataFrame) -> None:
    radius = df["pl_rade"].dropna()
    radius = radius[(radius > 0.3) & (radius < 30)]
    bins = np.logspace(np.log10(0.3), np.log10(30), 70)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(radius, bins=bins, color=COLORS[0], alpha=0.85)
    ax.set_xscale("log")
    ax.set_xticks([0.5, 1, 2, 4, 11.2, 20])
    ax.set_xticklabels(["0,5", "1\nTrái Đất", "2", "4\nSao Hải Vương", "11,2\nSao Mộc", "20"])
    ax.axvspan(1.5, 2.0, color="#e53e3e", alpha=0.12)
    ax.text(1.73, ax.get_ylim()[1] * 0.92, "\"thung lũng\nbán kính\"", ha="center", color="#c53030")
    ax.set_title("Phân bố kích thước ngoại hành tinh")
    ax.set_xlabel("Bán kính (lần Trái Đất, thang log)")
    ax.set_ylabel("Số hành tinh")
    fig.savefig(FIGURES / "3_phan_bo_ban_kinh.png")
    plt.close(fig)


def plot_habitable(df: pd.DataFrame) -> None:
    data = df.dropna(subset=["pl_insol", "pl_rade"])
    data = data[(data["pl_insol"] > 0) & (data["pl_rade"] < 25)]
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.axvspan(HZ_OUTER, HZ_INNER, color="#38a169", alpha=0.15, label="Vùng có thể sống (ước lượng)")
    ax.axhspan(0.5, 1.6, color="#2b6cb0", alpha=0.08, label="Kích thước đất đá (0,5–1,6 R⊕)")
    ax.scatter(data["pl_insol"], data["pl_rade"], s=7, alpha=0.45, color="#4a5568")
    ax.scatter(1, 1, marker="*", s=220, color="#2b6cb0", zorder=5)
    ax.annotate("Trái Đất", (1, 1), xytext=(8, -14), textcoords="offset points", weight="bold")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.invert_xaxis()  # bên trái nóng, bên phải lạnh: giống thứ tự xa dần khỏi sao
    ax.set_title("Hành tinh nào nằm trong \"vùng có thể sống\"?")
    ax.set_xlabel("Năng lượng nhận từ sao (lần Trái Đất, thang log) ← nóng hơn | lạnh hơn →")
    ax.set_ylabel("Bán kính (lần Trái Đất, thang log)")
    ax.legend(frameon=True, loc="lower right", facecolor="white", edgecolor="#cbd5e0")
    fig.savefig(FIGURES / "4_vung_co_the_song.png")
    plt.close(fig)


def top_earth_like(df: pd.DataFrame, n: int = 15) -> pd.DataFrame:
    data = df.dropna(subset=["pl_rade", "pl_insol"]).copy()
    data["esi"] = earth_similarity(data["pl_rade"], data["pl_insol"])
    top = data.sort_values("esi", ascending=False).head(n)
    table = top[["pl_name", "esi", "pl_rade", "pl_insol", "dist_ly", "disc_year"]].rename(columns={
        "pl_name": "Hành tinh",
        "esi": "ESI",
        "pl_rade": "Bán kính (R⊕)",
        "pl_insol": "Năng lượng (S⊕)",
        "dist_ly": "Khoảng cách (năm ánh sáng)",
        "disc_year": "Năm phát hiện",
    })
    table.to_csv(FIGURES / "top_earth_like.csv", index=False, float_format="%.2f", encoding="utf-8-sig")

    fig, ax = plt.subplots(figsize=(9, 6))
    ordered = top.iloc[::-1]
    ax.barh(ordered["pl_name"], ordered["esi"], color=COLORS[2])
    for y, value in enumerate(ordered["esi"]):
        ax.text(value + 0.003, y, f"{value:.2f}", va="center", fontsize=9)
    ax.set_xlim(ordered["esi"].min() - 0.05, 1.0)
    ax.set_title(f"{n} ngoại hành tinh giống Trái Đất nhất (chỉ số ESI, Trái Đất = 1)")
    ax.set_xlabel("Chỉ số tương đồng Trái Đất (ESI)")
    ax.grid(axis="y", visible=False)
    fig.savefig(FIGURES / "5_giong_trai_dat_nhat.png")
    plt.close(fig)
    return table


def summary(df: pd.DataFrame, table: pd.DataFrame) -> None:
    nearest = df.loc[df["dist_ly"].idxmin()]
    print(f"Tổng số ngoại hành tinh đã xác nhận: {len(df):,}".replace(",", "."))
    print(f"Số hệ sao: {df['hostname'].nunique():,}".replace(",", "."))
    print("\nTheo phương pháp phát hiện:")
    shares = df["method"].value_counts(normalize=True) * 100
    for method, share in shares.items():
        print(f"  {method:<22} {share:5.1f}%")
    print(f"\nGần nhất: {nearest['pl_name']} ({nearest['dist_ly']:.2f} năm ánh sáng)")
    print("\nTop 15 giống Trái Đất nhất:")
    print(table.to_string(index=False, float_format=lambda v: f"{v:.2f}"))


def main() -> None:
    FIGURES.mkdir(exist_ok=True)
    df = load()
    plot_discoveries(df)
    plot_mass_period(df)
    plot_radius(df)
    plot_habitable(df)
    table = top_earth_like(df)
    summary(df, table)
    print(f"\nĐã lưu biểu đồ vào {FIGURES}")


if __name__ == "__main__":
    main()
