import pandas as pd
import json
import os

# 1. 读取 Excel 文件
# 确保这里的文件名与你实际的完全一致
excel_path = 'pub.xlsx' 
try:
    df = pd.read_excel(excel_path)
except Exception as e:
    print(f"读取 Excel 失败: {e}")
    exit(1)

# 2. 统计“类型（会议/期刊/专著/专利等）”列中包含“论文”的行数
# 假设列名完全匹配
type_col = '类型（会议/期刊/专著/专利等）'
if type_col in df.columns:
    # 转换为字符串并去掉空格，防止有不可见字符干扰
    paper_count = df[type_col].astype(str).str.contains('论文', na=False).sum()
else:
    paper_count = 0
    print(f"警告: 未找到列 '{type_col}'，论文数默认为0")

# 3. 组装数据字典（引用、专利等暂时写死，等你后续提供数据源）
stats_data = {
    "paperCount": int(paper_count),
    "citationCount": 7000,       # 引用次数，后续可替换为动态计算
    "patentCount": 100,          # 授权专利，后续可替换为动态计算
    "pendingPatentCount": 200,   # 在审专利，后续可替换为动态计算
    "bookCount": 1               # 参与著书
}

# 4. 生成 js/stats.js
os.makedirs('../js', exist_ok=True)
with open('../js/stats.js', 'w', encoding='utf-8') as f:
    f.write("window.statsData = " + json.dumps(stats_data, ensure_ascii=False, indent=4) + ";\n")

print(f"✅ 成功生成 ../js/stats.js，统计到论文数量: {paper_count} 篇")