# ⚡ Excel 处理 - 快速开始

## 一句话总结
✅ 方案 1 (已实现): 无需安装，直接可用
❌ 方案 2 (需权限): 需要 `sudo apt install python3-openpyxl python3-pandas`

---

## 最简单的用法

### 处理单个文件
```bash
python3 ~/.openclaw/workspace/scripts/excel_processor.py data.xls all
```

### 只要 CSV
```bash
python3 ~/.openclaw/workspace/scripts/excel_processor.py data.xls csv
```

### 只要 JSON
```bash
python3 ~/.openclaw/workspace/scripts/excel_processor.py data.xls json
```

---

## 在 Python 代码中使用

```python
#!/usr/bin/env python3
import sys
sys.path.insert(0, '/home/netadmin/.openclaw/workspace')

from scripts.excel_processor import ExcelProcessor

# 创建处理器
processor = ExcelProcessor('海南2026重大项目-19ce.xls')

# 提取数据
processor.extract_text()      # 提取文本
processor.extract_projects()  # 提取项目名称
processor.categorize()        # 分类

# 查看结果
processor.print_summary()     # 打印摘要

# 导出
processor.to_csv('output.csv')    # 导出 CSV
processor.to_json('output.json')  # 导出 JSON
processor.to_markdown('output.md') # 导出 Markdown

# 访问原始数据
print(f"总项目数: {len(processor.projects)}")
print(f"分类结果: {processor.categories}")
```

---

## 自定义项目提取

```python
processor = ExcelProcessor('data.xls')
processor.extract_text()

# 方式 1: 修改关键词
custom_pattern = r'[\u4e00-\u9fff]{3,100}(?:公司|企业|集团|基金|平台)'
processor.extract_projects(pattern=custom_pattern)

# 方式 2: 直接修改 raw_text
processor.categorize()
processor.print_summary()
```

---

## 常见问题

**Q: 找不到 Workbook 流？**
A: 文件可能格式不对。检查: `file data.xls`

**Q: 中文乱码？**
A: 脚本自动尝试多种编码，如果失败可手动指定:
```python
processor.raw_text = processor.raw_text.encode('utf-16-le').decode('gb2312', errors='ignore')
```

**Q: 提取的项目不完整？**
A: 修改正则表达式中的关键词或长度限制:
```python
pattern = r'[\u4e00-\u9fff]{2,200}(?:项目|工程|园|中心|基地|示范|平台|产业|创新|设施|服务|工厂)'
```

**Q: 想要 openpyxl/pandas 完整功能？**
A: 需要系统权限，请运行:
```bash
sudo apt install python3-openpyxl python3-pandas python3-pip
```

然后就可以用完整的 pandas/openpyxl 了。

---

## 文件位置速查

| 文件 | 位置 | 说明 |
|------|------|------|
| 脚本 | `~/.openclaw/workspace/scripts/excel_processor.py` | 主程序 |
| 快速入门 | `~/.openclaw/workspace/EXCEL_QUICK_START.md` | 本文件 |
| 完整说明 | `~/.openclaw/workspace/README_EXCEL.md` | 详细文档 |
| 安装指南 | `~/.openclaw/workspace/EXCEL_INSTALL_GUIDE.md` | 7 种安装方案 |

---

## 一句话命令

处理当前目录所有 Excel:
```bash
for f in *.xls; do python3 ~/.openclaw/workspace/scripts/excel_processor.py "$f" csv; done
```

批量导出 JSON:
```bash
for f in *.xls; do python3 ~/.openclaw/workspace/scripts/excel_processor.py "$f" json; done
```

---

## 脚本输出示例

```
📖 正在处理: 海南2026重大项目-19ce.xls
✅ 成功用 utf-16-le 解码 (5248 个中文字符)
✅ 找到 93 个项目
✅ 分类完成: 7 类

============================================================
📊 Excel 文件分析摘要
============================================================
文件: 海南2026重大项目-19ce.xls
总项目数: 93

分类统计:
  项目: 61 项
  工程: 21 项
  基地: 5 项
  中心: 3 项
  产业园: 1 项
  园区: 1 项
  其他: 1 项

Top 10 项目:
   1. 海口国家高新区广东海南先进制造业合作...
   2. 海口国家高新区广东海南先进制造业合作...
   ...

============================================================

✅ 已保存到: 海南2026重大项目-19ce.csv
✅ 已保存到: 海南2026重大项目-19ce.json
✅ 已保存到: 海南2026重大项目-19ce.md
```

---

## 下一步

1. ✅ 现在就用: `python3 scripts/excel_processor.py data.xls all`
2. 📖 想了解更多: 阅读 `README_EXCEL.md`
3. 🔧 要安装完整功能: 参考 `EXCEL_INSTALL_GUIDE.md`
4. 💡 有新需求: 修改 `scripts/excel_processor.py`

---

**Ready? Go!** 🚀

