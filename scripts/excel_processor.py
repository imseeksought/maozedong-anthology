#!/usr/bin/env python3
"""
Excel 处理工具 - 无额外依赖版本
支持：BIFF8/OLE2 格式 (*.xls)
使用：olefile (内置库) + 正则表达式 + 二进制解析
"""

import olefile
import re
import struct
import csv
import sys
import json
from pathlib import Path
from collections import defaultdict


class ExcelProcessor:
    """Excel 文件处理器"""
    
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.data = {}
        self.projects = []
        
    def extract_text(self):
        """从 Excel 文件提取文本"""
        try:
            ole = olefile.OleFileIO(str(self.file_path))
            
            if not ole.exists('Workbook'):
                print("❌ 错误: 找不到 Workbook 流")
                return False
                
            wb_stream = ole.openstream('Workbook')
            wb_data = wb_stream.read()
            
            # 尝试多种编码
            for encoding in ['utf-16-le', 'utf-16-be', 'gb2312', 'utf-8']:
                try:
                    text = wb_data.decode(encoding, errors='ignore')
                    chinese_count = len(re.findall(r'[\u4e00-\u9fff]', text))
                    if chinese_count > 100:  # 至少有足够的中文字符
                        self.raw_text = text
                        print(f"✅ 成功用 {encoding} 解码 ({chinese_count} 个中文字符)")
                        ole.close()
                        return True
                except:
                    continue
            
            ole.close()
            print("❌ 无法用任何编码解码文件")
            return False
            
        except Exception as e:
            print(f"❌ 错误: {e}")
            return False
    
    def extract_projects(self, pattern=None):
        """提取项目名称"""
        if not hasattr(self, 'raw_text'):
            return False
            
        if pattern is None:
            # 默认项目名称模式
            pattern = r'[\u4e00-\u9fff]{4,50}(?:项目|建设|工程|园|中心|基地|示范|平台|创新|产业)'
        
        matches = re.findall(pattern, self.raw_text)
        self.projects = sorted(set(matches), key=len, reverse=True)
        
        print(f"✅ 找到 {len(self.projects)} 个项目")
        return True
    
    def categorize(self):
        """分类项目"""
        categories = defaultdict(list)
        
        for proj in self.projects:
            cat = '其他'
            if '项目' in proj:
                cat = '项目'
            elif '工程' in proj:
                cat = '工程'
            elif '中心' in proj:
                cat = '中心'
            elif '产业' in proj:
                cat = '产业园'
            elif '园' in proj:
                cat = '园区'
            elif '基地' in proj:
                cat = '基地'
            
            categories[cat].append(proj)
        
        self.categories = categories
        print(f"✅ 分类完成: {len(categories)} 类")
        return True
    
    def to_csv(self, output_path):
        """导出为 CSV"""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['序号', '项目名称', '分类'])
            
            for i, (cat, projs) in enumerate(sorted(self.categories.items()), 1):
                for j, proj in enumerate(projs, 1):
                    writer.writerow([i*100+j, proj, cat])
        
        print(f"✅ 已保存到: {output_path}")
        return True
    
    def to_json(self, output_path):
        """导出为 JSON"""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        data = {
            'file': str(self.file_path),
            'total_projects': len(self.projects),
            'categories': {k: len(v) for k, v in self.categories.items()},
            'projects': {
                cat: projs for cat, projs in self.categories.items()
            }
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 已保存到: {output_path}")
        return True
    
    def to_markdown(self, output_path):
        """导出为 Markdown"""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"# Excel 数据提取\n\n")
            f.write(f"**文件**: {self.file_path.name}\n")
            f.write(f"**总项目数**: {len(self.projects)}\n\n")
            
            f.write("## 分类统计\n\n")
            for cat, projs in sorted(self.categories.items(), 
                                    key=lambda x: len(x[1]), reverse=True):
                f.write(f"- **{cat}**: {len(projs)} 项\n")
            
            f.write("\n## 项目清单\n\n")
            for i, proj in enumerate(self.projects, 1):
                f.write(f"{i}. {proj}\n")
        
        print(f"✅ 已保存到: {output_path}")
        return True
    
    def print_summary(self):
        """打印摘要"""
        print("\n" + "="*60)
        print(f"📊 Excel 文件分析摘要")
        print("="*60)
        print(f"文件: {self.file_path.name}")
        print(f"总项目数: {len(self.projects)}")
        print(f"\n分类统计:")
        for cat, projs in sorted(self.categories.items(), 
                                key=lambda x: len(x[1]), reverse=True):
            print(f"  {cat}: {len(projs)} 项")
        print("\nTop 10 项目:")
        for i, proj in enumerate(self.projects[:10], 1):
            print(f"  {i:2d}. {proj}")
        print("="*60 + "\n")


def main():
    if len(sys.argv) < 2:
        print("""
使用方法:
  python3 excel_processor.py <excel_file> [output_format]

参数:
  excel_file      - Excel 文件路径 (*.xls)
  output_format   - 输出格式 (csv|json|md|all) [默认: all]

示例:
  python3 excel_processor.py data.xls all
  python3 excel_processor.py data.xls csv
  python3 excel_processor.py data.xls json
        """)
        return 1
    
    excel_file = sys.argv[1]
    output_fmt = sys.argv[2] if len(sys.argv) > 2 else 'all'
    
    # 处理 Excel
    processor = ExcelProcessor(excel_file)
    
    print(f"📖 正在处理: {excel_file}")
    if not processor.extract_text():
        return 1
    
    if not processor.extract_projects():
        return 1
    
    if not processor.categorize():
        return 1
    
    processor.print_summary()
    
    # 导出
    base_path = Path(excel_file).stem
    
    if output_fmt in ['all', 'csv']:
        processor.to_csv(f"{base_path}.csv")
    if output_fmt in ['all', 'json']:
        processor.to_json(f"{base_path}.json")
    if output_fmt in ['all', 'md']:
        processor.to_markdown(f"{base_path}.md")
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
