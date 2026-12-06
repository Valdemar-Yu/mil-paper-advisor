# 用户自定义素材沉淀区 (`assets/custom/`)

这个目录专门留给你日常补充、沉淀自己喜欢的框架模块、自定义图标、实验图或可视化分析模板，不会和内置素材混在一起。

## 子目录划分
- `custom/framework/`：你自己沉淀的框架图组件、自定义 TikZ 宏或 SVG 图标。
- `custom/experiments/`：你自己常用的定量实验图（`.tex` 或 `.py`）。
- `custom/visualization/`：你自己常用的可视化分析 / 定性对比脚本或模板。

## 怎么快速添加一条新素材
1. **最省事的方式**：在对话里画完一张满意的图后，直接说一句：
   > “用 `mil-paper-assets` 把刚才图里的 XX 模块抽出来存进素材库”
   Agent 会自动去掉论文专属名字、把颜色替换成通用主题变量（`mPri*` / `mSec*` / `mBase*` / `mWarm*` / `mAlert*`），放进对应子目录并登记到 `../catalog.yaml`。
2. **手动上传到 GitHub**：直接把 `.tex` / `.svg` / `.py` 拖进对应子目录，并按 `../catalog.yaml` 末尾的格式补 6 行索引即可（颜色优先使用 `mPriFill` / `mPriLine` / `mPriDark` 等语义变量，这样切 5 套主题时能自动换色）。
