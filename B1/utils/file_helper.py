"""
PHẦN 1: PHÂN TÍCH

1. Tại sao 'from math import *' là Anti-pattern?

- Gây ô nhiễm namespace (namespace pollution).
- Khó xác định hàm/biến đến từ đâu.
- Dễ xảy ra xung đột tên với các hàm tự định nghĩa.
- Làm giảm khả năng đọc hiểu và bảo trì mã nguồn.

Ví dụ không nên dùng:
    from math import *

Nên dùng:
    import math
hoặc:
    from math import sqrt

-------------------------------------------------

2. Để biến một thư mục thành Package cần gì?

Cần file:
    __init__.py

Vai trò:
- Đánh dấu thư mục là Python Package.
- Cho phép import module bên trong package.
- Có thể chứa mã khởi tạo package nếu cần.

-------------------------------------------------

3. Folder Tree sau khi tối ưu

project/
│
├── main.py
│
├── utils/
│   ├── __init__.py
│   └── file_helper.py
│
└── core/
    ├── __init__.py
    ├── geo_calculator.py
    └── time_estimator.py
"""

import os


def create_log_dir(dir_name):
    """
    Tạo thư mục log nếu chưa tồn tại.
    Tránh lỗi FileExistsError.
    """
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)

    return True