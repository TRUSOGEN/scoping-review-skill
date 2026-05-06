# Scoping Review Skill

一个用于规划、诊断、写作和修改 academic scoping review 的 AI agent skill。

这个 skill 适用于不同研究领域，核心目标是帮助研究者写出更严谨、更有证据约束的 scoping review。它强调 research questions、search strategy、inclusion/exclusion criteria、data charting、RQ-based synthesis，以及 Results 和 Discussion 的清晰分离。

## 核心用途

这个 skill 可以帮助你：

- 优化 scoping review research questions
- 设计 search strategy
- 撰写 inclusion and exclusion criteria
- 设计 data charting table
- 根据 data charting table 做 RQ-based synthesis
- 撰写 Methods、Results、Discussion、Limitations、Future Work、Conclusion
- 检查 unsupported claims 和 over-interpretation
- 根据导师或 reviewer feedback 修改文章
- 输出 LaTeX / Overleaf-ready academic text

## 设计原则

这个 skill 的核心规则是：

> 不编造证据。

它优先保证：

- 基于 data charting 的分析
- 透明的方法描述
- 谨慎的 academic phrasing
- Results 和 Discussion 分离
- 明确暴露 limitations
- 更稳妥的 research gap 表述
- 可复用的 academic workflow

## 这个 skill 不做什么

这个 skill 不应该：

- 编造 citation
- 编造 study counts
- 编造 PRISMA numbers
- 编造 search dates 或 databases
- 编造 paper findings
- 把 scoping review 写成 causal argument
- 做没有证据支持的 universal gap claims
- 把证据薄弱的观点润色成看起来很强但其实不可靠的 academic claim

## 适合使用的场景

适合用于：

- academic scoping review
- literature mapping paper
- structured literature review draft
- data charting table analysis
- RQ-based synthesis
- supervisor revision task
- journal / conference manuscript preparation
- LaTeX / Overleaf conversion

## 文件结构

```text
scoping-review-skill/
├── SKILL.md
├── README.md
├── references/
│   ├── review-framework.md
│   ├── evidence-discipline.md
│   ├── acm-latex-rules.md
│   ├── rq-synthesis-patterns.md
│   ├── supervisor-feedback-rules.md
│   ├── domain-context-template.md
│   └── phrasebank-scoping-review.md
├── examples/
├── scripts/
└── assets/