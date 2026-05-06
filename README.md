# Scoping Review Skill

一个用于规划、诊断、写作和修改 academic scoping review 的 AI agent skill。

主要适用于 HCI、interaction design、eVTOL/UAM 乘客通信、spatial audio、auditory display、multimodal interfaces 和 automation transparency 研究方向。核心目标是帮助研究者写出更严谨、更有证据约束的 scoping review，强调 research questions、search strategy、三阶段筛选流程、data charting、RQ-based synthesis，以及 Results 和 Discussion 的清晰分离。

## 核心用途

这个 skill 可以帮助你：

- 优化 scoping review research questions
- 设计 search strategy 和 database selection
- 撰写 inclusion and exclusion criteria
- 记录三阶段筛选流程（Round 1 → Snowballing → Round 2）
- 设计 data charting table schema
- 根据 data charting table 做 RQ-based synthesis
- 撰写 Methods、Results、Discussion、Limitations、Future Work、Conclusion
- 检查 unsupported claims 和 over-interpretation
- 根据导师或 reviewer feedback 修改文章
- 输出 ACM / Overleaf-ready LaTeX
- **自动去重**：上传多个数据库导出文件，Claude 直接帮你合并去重
- **自动校验 PRISMA 数字**：告诉 Claude 你的筛选数字，自动检查一致性并生成 LaTeX 流程图

## 自动脚本功能

这个 skill 包含两个 Python 脚本，支持两种调用方式：

- **Claude 网页版**：自动在云端执行，无需本地 Python 环境，上传文件或说出数字即可。
- **Claude Code / Codex**：脚本在本地执行，需提前安装依赖（见下方"本地手动跑"一节）。

### deduplicate.py — 多数据库去重

**触发方式**：把 ACM、Scopus、Google Scholar 等数据库导出的 CSV 或 Excel 文件上传给 Claude（网页版），说"帮我去重"，Claude 会在云端自动运行脚本并返回结果；在 Claude Code 中同样支持，脚本在本地执行。

支持格式：`.csv` / `.xlsx`
支持来源：任意数量的数据库，列名自动识别（Title/DOI/Year 等变体均可）
输出：去重后的合并文件 + 报告（每个库多少条、去掉多少重复、剩余多少唯一记录）

### prisma_flow.py — PRISMA 校验与流程图

**触发方式**：告诉 Claude（网页版或 Claude Code）你的筛选数字（Round 1 多少条、snowballing 多少条、最终多少篇），Claude 自动校验数字是否一致，并生成可直接贴入 Overleaf 的 LaTeX tikz 流程图。

输入：各阶段筛选数字（可以直接说，不需要格式）
输出：
- 校验报告（有没有数字对不上）
- PRISMA 流程图 `.tex` 文件（粘贴进 Overleaf 即可渲染）

## 设计原则

这个 skill 的核心规则是：

> 不编造证据。

它优先保证：

- 基于 data charting 的分析
- 透明的方法描述（含 snowballing 流程）
- 谨慎的 academic phrasing
- Results 和 Discussion 分离
- 明确暴露 limitations
- 更稳妥的 research gap 表述
- 可复用的 academic workflow

## 这个 skill 不做什么

这个 skill 不应该：

- 编造 citation
- 编造 study counts 或 PRISMA numbers
- 编造 search dates 或 databases
- 编造 paper findings
- 把 scoping review 写成 causal argument
- 做没有证据支持的 universal gap claims
- 把证据薄弱的观点润色成看起来很强但其实不可靠的 academic claim

## 适合使用的场景

- academic scoping review（尤其是 HCI / eVTOL / audio 方向）
- literature mapping paper
- data charting table analysis
- RQ-based synthesis
- supervisor revision task
- ACM / CHI / IMWUT conference manuscript preparation
- LaTeX / Overleaf conversion
- 多数据库记录去重
- PRISMA 流程图生成

## 文件结构

```text
scoping-review-skill/
├── SKILL.md                              # 主入口，包含完整工作流和触发逻辑
├── README.md                             # 本文件
├── references/
│   ├── review-framework.md              # RQ 设计、搜索策略、三阶段筛选、charting schema
│   ├── evidence-discipline.md           # 证据约束规则，防止 overclaim
│   ├── acm-latex-rules.md               # ACM/Overleaf LaTeX 格式规范（含图表模板）
│   ├── rq-synthesis-patterns.md         # RQ-based Results 写作模板
│   ├── supervisor-feedback-rules.md     # 根据导师意见修改的策略
│   ├── evtol-uam-context.md             # eVTOL/UAM 领域专用 context（核心领域文件）
│   ├── domain-context-template.md       # 通用领域配置模板（用于非 eVTOL 场景）
│   └── phrasebank-scoping-review.md     # 学术表达短语库
├── examples/
│   ├── methods-section-template.md      # Methods 章节完整模板（含三阶段筛选）
│   └── results-section-example.md       # Results 章节示例（含正确/错误对照）
└── scripts/
    ├── deduplicate.py                   # 多数据库去重（Claude 自动调用）
    ├── prisma_flow.py                   # PRISMA 校验 + LaTeX tikz 流程图（Claude 自动调用）
    └── requirements.txt                 # Python 依赖（Claude 安装时自动处理）
```

## 如果你想本地手动跑脚本

安装依赖：

```bash
pip install -r scripts/requirements.txt
```

去重：
```bash
python scripts/deduplicate.py \
  --inputs acm.csv scopus.csv scholar.csv \
  --sources ACM Scopus Scholar \
  --output deduped.csv --report
```

PRISMA 校验：
```bash
python scripts/prisma_flow.py \
  --db-acm 87 --db-scopus 143 --db-scholar 82 \
  --r1-total 248 --r1-excluded 214 \
  --snowball-candidates 24 --snowball-excluded 11 \
  --r2-excluded 7 --final 40 \
  --output prisma_flow.tex
```

生成的 `.tex` 文件可直接粘贴到 Overleaf，需要 `tikz` 和 `arrows.meta` 库（ACM 模板默认包含）。

## 版本

v2.1.0 — 新增脚本自动执行逻辑（`deduplicate.py` 和 `prisma_flow.py` 由 Claude 自动调用），更新 README 说明。
