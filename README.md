# Khám phá ngoại hành tinh bằng dữ liệu NASA

Phân tích **6.488 ngoại hành tinh** (hành tinh quay quanh các ngôi sao khác ngoài Mặt Trời) đã được xác nhận, lấy từ [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/). Dự án dùng Python, pandas và matplotlib để trả lời ba câu hỏi:

1. Con người đã tìm ra các hành tinh này bằng cách nào và từ khi nào?
2. Các hệ hành tinh khác có giống Hệ Mặt Trời không?
3. Hành tinh nào giống Trái Đất nhất?

> Dữ liệu được tải ngày 20/12/2026. Khi chạy lại, các con số sẽ thay đổi vì NASA liên tục cập nhật.

## Kết quả chính

| | |
|---|---|
| Số ngoại hành tinh đã xác nhận | **6.488** |
| Số hệ sao có hành tinh | **4.877** |
| Phát hiện bằng phương pháp quá cảnh | **74%** |
| Ngoại hành tinh gần nhất | **Proxima Centauri b**, cách 4,24 năm ánh sáng |
| Giống Trái Đất nhất (theo ESI) | **Teegarden's Star b**, ESI = 0,97, cách 12,5 năm ánh sáng |

### 1. Kính viễn vọng Kepler đã thay đổi tất cả

![Số hành tinh phát hiện theo năm](figures/1_phat_hien_theo_nam.png)

- Trước năm 2010, phần lớn hành tinh được tìm thấy bằng phương pháp **vận tốc xuyên tâm**: đo sự "lắc lư" nhỏ của ngôi sao khi bị hành tinh kéo.
- Từ khi kính viễn vọng Kepler hoạt động, phương pháp **quá cảnh** chiếm ưu thế. Phương pháp này đo độ tối đi rất nhỏ của ngôi sao khi hành tinh đi ngang qua phía trước.
- Hai đỉnh nhọn vào năm 2014 và 2016 là lúc nhóm Kepler xác nhận hàng loạt hành tinh cùng lúc. Riêng năm 2016 có gần 1.500 hành tinh.
- Từ năm 2018, kính TESS tiếp tục công việc này. *(Số liệu năm 2026 chưa đủ cả năm.)*

### 2. Hệ Mặt Trời của chúng ta khá "khác thường"

![Khối lượng và chu kỳ quỹ đạo](figures/2_khoi_luong_chu_ky.png)

- Có cả một nhóm **"Sao Mộc nóng"**: hành tinh khí khổng lồ quay quanh sao chỉ trong vài ngày. Hệ Mặt Trời không có loại hành tinh này.
- Rất nhiều hành tinh có quỹ đạo ngắn hơn cả Sao Thủy (88 ngày).
- Lưu ý: điều này một phần do **sai lệch chọn mẫu**. Hành tinh lớn và ở gần sao dễ phát hiện nhất, còn những hành tinh như Trái Đất (nhỏ, chu kỳ 1 năm) rất khó tìm.

![Phân bố bán kính](figures/3_phan_bo_ban_kinh.png)

- Loại hành tinh phổ biến nhất có kích thước **từ 1 đến 4 lần Trái Đất** ("siêu Trái Đất" và "tiểu Sao Hải Vương"), nhưng Hệ Mặt Trời không có hành tinh nào như vậy.
- Quanh mức 1,5–2 lần Trái Đất có một chỗ trũng gọi là **"thung lũng bán kính"**. Các nhà khoa học cho rằng ở kích thước này, nhiều hành tinh bị bức xạ của sao thổi bay mất lớp khí quyển.

### 3. Đi tìm "Trái Đất thứ hai"

![Vùng có thể sống](figures/4_vung_co_the_song.png)

Một hành tinh có khả năng có nước lỏng khi nó **nhận lượng năng lượng từ sao vừa phải** (dải màu xanh lá) và có **kích thước của hành tinh đất đá** (dải màu xanh dương). Chỉ một số rất ít hành tinh nằm ở chỗ hai dải giao nhau.

![Top giống Trái Đất](figures/5_giong_trai_dat_nhat.png)

Bảng xếp hạng dùng **Chỉ số tương đồng Trái Đất (ESI)**, tính từ bán kính và năng lượng nhận được từ sao. Trái Đất có ESI = 1.

```
ESI = 1 − √( ½ · [ ((R − 1)/(R + 1))² + ((S − 1)/(S + 1))² ] )
```

với R là bán kính và S là năng lượng nhận từ sao, cả hai đều tính theo đơn vị của Trái Đất ([Schulze-Makuch và cộng sự, 2011](https://doi.org/10.1089/ast.2010.0592)). Bảng đầy đủ nằm ở [figures/top_earth_like.csv](figures/top_earth_like.csv).

Điều thú vị: **cả 15 hành tinh** trong top này đều quay quanh **sao lùn đỏ** (nhiệt độ bề mặt dưới 4.000 K, trong khi Mặt Trời khoảng 5.800 K). Lý do là sao lùn đỏ nhỏ và mờ, nên hành tinh cỡ Trái Đất ở gần chúng dễ phát hiện hơn nhiều. Vài hành tinh còn ở rất gần chúng ta, như Teegarden's Star b, Ross 128 b và GJ 1061 c, cách khoảng 11–12 năm ánh sáng.

**Hạn chế:** ESI chỉ so sánh kích thước và năng lượng nhận được. Chỉ số này không cho biết hành tinh có khí quyển, có nước hay có sự sống hay không. Sao lùn đỏ cũng thường phát ra các đợt bùng nổ bức xạ mạnh, có thể gây hại cho sự sống.

## Chạy dự án

Cần Python 3.10 trở lên.

```bash
# 1. Tạo môi trường ảo và cài thư viện
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt

# 2. Tải dữ liệu mới nhất từ NASA
python src/fetch_data.py

# 3. Phân tích và vẽ biểu đồ
python src/analyze.py
```

## Cấu trúc thư mục

```
├── data/exoplanets.csv     # dữ liệu tải từ NASA
├── figures/                # biểu đồ và bảng kết quả
├── src/
│   ├── fetch_data.py       # tải dữ liệu qua API TAP của NASA
│   └── analyze.py          # làm sạch, phân tích, vẽ biểu đồ
└── requirements.txt
```

## Hướng phát triển

- [ ] Viết bằng Jupyter Notebook để vừa có code vừa có lời giải thích
- [ ] Biểu đồ tương tác bằng Plotly (rê chuột để xem tên hành tinh)
- [ ] So sánh các loại sao chủ (sao lùn đỏ, sao giống Mặt Trời…)
- [ ] Dự đoán khối lượng hành tinh từ bán kính bằng hồi quy
- [ ] Làm dashboard bằng Streamlit

## Nguồn dữ liệu

Dự án này sử dụng NASA Exoplanet Archive, do Caltech vận hành theo hợp đồng với NASA trong chương trình Exoplanet Exploration Program. Dữ liệu lấy từ bảng *Planetary Systems Composite Parameters*.

## Giấy phép

[MIT](LICENSE)
