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
    ├── deduplicate.py                   # 多数据库去重工具（CSV/Excel 输入输出）
    ├── prisma_flow.py                   # PRISMA 数字校验 + LaTeX tikz 流程图生成
    └── requirements.txt                 # Python 依赖：pandas, openpyxl, rapidfuzz
```

## 脚本使用

安装依赖：

```bash
pip install -r scripts/requirements.txt
```

### deduplicate.py — 多数据库去重

```bash
# 基本用法
python scripts/deduplicate.py \
  --inputs acm.csv scopus.csv scholar.csv \
  --sources ACM Scopus Scholar \
  --output deduped.csv \
  --report

# Excel 输入输出
python scripts/deduplicate.py \
  --inputs acm.xlsx scopus.xlsx \
  --output deduped.xlsx --report

# 同时保存被去掉的重复记录
python scripts/deduplicate.py \
  --inputs acm.csv scopus.csv scholar.csv \
  --output deduped.csv \
  --keep-duplicates-file duplicates.csv --report
```

输入文件需要有 title 列（自动识别 `Title`/`Paper Title` 等变体），DOI 和 Year 列可选但有助于提升去重准确性。

### prisma_flow.py — PRISMA 校验与 LaTeX 生成

```bash
# 校验数字（不生成 LaTeX）
python scripts/prisma_flow.py \
  --db-acm 87 --db-scopus 143 --db-scholar 82 \
  --r1-total 248 --r1-excluded 214 \
  --snowball-candidates 24 --snowball-excluded 11 \
  --r2-excluded 7 \
  --r2-exclusion-reasons "Wrong domain:3,No full text:2,Not HCI:2" \
  --final 40 --validate-only

# 生成 LaTeX tikz 流程图
python scripts/prisma_flow.py \
  --db-acm 87 --db-scopus 143 --db-scholar 82 \
  --r1-total 248 --r1-excluded 214 \
  --snowball-candidates 24 --snowball-excluded 11 \
  --r2-excluded 7 \
  --r2-exclusion-reasons "Wrong domain:3,No full text:2,Not HCI:2" \
  --final 40 \
  --output prisma_flow.tex

# 从 charting 表格推断最终数字
python scripts/prisma_flow.py \
  --charting charting_table.xlsx \
  --r1-total 248 --r1-excluded 214 \
  --snowball-candidates 24 --snowball-excluded 11 \
  --r2-excluded 7 --summary
```

生成的 `.tex` 文件可直接复制到 Overleaf，需要 `tikz` 和 `arrows.meta` 库（ACM 模板默认包含）。

## 版本

v2.0.0 — 新增 `review-framework.md`、`evtol-uam-context.md`，补全三阶段筛选流程，更新所有 examples，修正文件引用。