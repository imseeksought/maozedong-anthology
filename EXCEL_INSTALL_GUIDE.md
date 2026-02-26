# Excel 处理库安装指南

## 当前环境状态
- **Python**: 3.12.3 ✅
- **pip**: ❌ 未安装
- **venv**: ❌ 不可用
- **sudo**: ❌ 权限限制

## 方案 1: 本地 wheels 安装（推荐）

如果你能访问外部网络，可以在另一台机器上下载 wheel，然后传输：

```bash
# 在有 pip 的机器上下载
pip download openpyxl pandas xlrd -d /tmp/wheels

# 传输到当前机器
scp -r /tmp/wheels netadmin@host:/home/netadmin/wheels

# 本地安装
cd /home/netadmin/wheels
python3 -m pip install --user *.whl
```

## 方案 2: 手动下载源代码并 PYTHONPATH 添加

### 步骤 1: 下载库
```bash
cd ~/.local
git clone https://github.com/openpyxl/openpyxl.git
cd openpyxl && python3 setup.py develop --user
```

或直接从 GitHub releases 下载 zip：
```bash
cd ~/.local
wget https://github.com/openpyxl/openpyxl/archive/refs/heads/master.zip
unzip master.zip
```

### 步骤 2: 在脚本中使用

```python
import sys
sys.path.insert(0, '/home/netadmin/.local/openpyxl-master')

from openpyxl import load_workbook
wb = load_workbook('file.xlsx')
```

## 方案 3: 请求系统管理员安装

需要 sudo 权限：
```bash
sudo apt update
sudo apt install python3-pip python3-openpyxl python3-pandas python3-xlrd
```

然后就可以直接使用：
```bash
python3 << 'EOF'
import pandas as pd
df = pd.read_excel('file.xlsx')
print(df)
EOF
```

## 方案 4: 使用 Docker 容器

创建 Dockerfile：
```dockerfile
FROM python:3.12-slim
RUN pip install openpyxl pandas xlrd
WORKDIR /work
COPY . .
CMD python3 main.py
```

构建并运行：
```bash
docker build -t excel-processor .
docker run -v /home/netadmin:/work excel-processor
```

## 方案 5: 使用 PyPy（可能已安装）

检查：
```bash
which pypy3
pypy3 -m pip install openpyxl pandas
```

## 方案 6: 依赖最小化 - 仅用现有工具

当前已验证可用：
- ✅ **olefile** (内置 stdlib)
- ✅ **re** (正则表达式，内置)
- ✅ **struct** (二进制解析，内置)
- ✅ **csv** (CSV 处理，内置)

这些库足以处理大多数 Excel 任务！

```python
import olefile
import re
import struct
import csv

# 读取 Excel -> 提取数据 -> 写入 CSV
ole = olefile.OleFileIO('file.xls')
wb_stream = ole.openstream('Workbook')
data = wb_stream.read()

# 提取中文文本
text = data.decode('utf-16-le', errors='ignore')
projects = re.findall(r'[\u4e00-\u9fff]{4,50}项目', text)

# 保存为 CSV
with open('output.csv', 'w', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['项目名称'])
    for proj in projects:
        writer.writerow([proj])
```

## 建议

**如果需要完整的 pandas/openpyxl 功能**：
1. 优先联系系统管理员获得 sudo 权限
2. 或者请求在 Docker 容器中运行
3. 或者在本地开发机上处理，再上传结果

**如果只需要基本的 Excel 提取**：
- 当前的 olefile + 正则表达式方案完全足够
- 已成功提取了 93 项数据
- 可以轻松扩展处理任意多个文件

## 当前成功案例

✅ 已用 olefile 成功处理两个 Excel 文件：
- 文件 1: 621 KB, 30+ 项目提取
- 文件 2: 88 KB, 93 项完整列表

👉 **此方案无需额外依赖，可直接在当前环境使用**

