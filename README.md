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
│   ├── methods-section-template.md
│   └── results-section-example.md
├── scripts/
└── assets/
```

## reference 文件说明

| 文件 | 用途 |
|---|---|
| `references/review-framework.md` | scoping review framework、methods 和 synthesis structure |
| `references/evidence-discipline.md` | grounded claims 和 avoiding unsupported evidence 的规则 |
| `references/acm-latex-rules.md` | LaTeX / Overleaf / ACM-compatible formatting 指南 |
| `references/rq-synthesis-patterns.md` | RQ-based Results section 的写作模式 |
| `references/supervisor-feedback-rules.md` | 根据 supervisor / reviewer comments 修改文章的规则 |
| `references/domain-context-template.md` | 将 skill 适配到不同研究领域的通用模板 |
| `references/phrasebank-scoping-review.md` | 谨慎、稳妥的 scoping review academic phrasing |

## 示例 Prompt

### 诊断文章结构

```text
Use $scoping-review.

Diagnose this scoping review draft. Focus on whether the research questions are suitable for a scoping review, whether the Results section over-interprets the data, and whether the Discussion is clearly separated from descriptive findings.
```

### 分析 data charting table

```text
Use $scoping-review.

Analyze this data charting table and produce an RQ-based descriptive synthesis. Do not infer beyond the charted fields. Flag missing or inconsistent coding.
```

### 重写 Results

```text
Use $scoping-review.

Rewrite the Results section so it only reports descriptive patterns from the charted data. Move interpretation, implications, and recommendations into Discussion.
```

### 转换为 LaTeX

```text
Use $scoping-review.

Convert this Methods and Results draft into LaTeX-ready academic prose. Use section and subsection commands. Do not invent citation keys.
```

## 安装方法

把这个 repository clone 或复制到你的 agent skills 文件夹。

示例：

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/YOUR-USERNAME/scoping-review-skill.git ~/.agents/skills/scoping-review
```

然后重启你的 agent 环境，并检查 skill 是否出现在 skills list 中。

## 本地开发与同步

每次修改 skill 后，可以同步到本地 agent skills 目录：

```bash
rm -rf ~/.agents/skills/scoping-review
cp -R "/path/to/scoping-review-skill" ~/.agents/skills/scoping-review
```

如果你的 Codex 同时使用 `~/.codex/skills`，也同步一份：

```bash
rm -rf ~/.codex/skills/scoping-review
mkdir -p ~/.codex/skills
cp -R "/path/to/scoping-review-skill" ~/.codex/skills/scoping-review
```

## 推荐测试 Prompt

```text
Use $scoping-review.

Create a diagnostic checklist for a generic academic scoping review.

Focus on:
1. Whether the RQs are suitable for a scoping review
2. Whether Results and Discussion are separated
3. Whether data charting fields support the Results structure
4. Whether adjacent-domain evidence is properly justified

Do not mention any specific research domain unless I provide one.
```

## 当前状态

Version: 1.0.0  
Scope: General academic scoping review support  
Type: Instruction-only skill  

## License

MIT