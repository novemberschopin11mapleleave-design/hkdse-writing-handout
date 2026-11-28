# HKDSE Writing Handout

把 HKDSE English Paper 2 的题目、立场、论点、15 个词汇、10 个句型、开头段和结尾段，整理成一份可以直接打印的 A4 讲义。

它不是通用模板生成器。它保留你给的内容和教学逻辑，只做四件事：清理、翻译、语法标注、排版。

介绍页：https://novemberschopin11mapleleave-design.github.io/hkdse-writing-handout/

![讲义预览](docs/preview-1.png)

## 输出长什么样

- 题目放在最前面，英文原题后紧接中文翻译
- 立场、论点、反驳、200 字蓝图、Ideas 按固定顺序排列
- 15 个核心词：词性、中英释义、搭配、例句、翻译、省略号说明
- 10 个句型：公式、省略号填什么词性、主谓宾/从句拆解、例句、翻译
- 开头段与结尾段：写作策略、示范、逐段中文翻译、用词点评
- 白底黑字，最多三种荧光笔颜色，无封面、无目录、无多余说明
- 每个英文段落后面都有“译：”，不会把翻译丢到附录

## 适合什么场景

- 你已经备好题目、idea、vocab、sentence pattern、开头和结尾写法
- 你想把它整理成学生能直接拿去做笔记的讲义
- 你要的是“像老师自己做的”排版，而不是彩色报告或 AI 风格页面
- 你需要反复做同一类 DSE Paper 2 写作讲义

## 安装

下载 `hkdse-writing-handout.skill`，解压后把 `hkdse-writing-handout` 文件夹放进你的 skills 目录。

也可以直接克隆本仓库，把整个文件夹作为 skill 使用。

```bash
git clone https://github.com/novemberschopin11mapleleave-design/hkdse-writing-handout.git
```

## 使用

把材料交给 skill，例如：

> 像今天这样：题目在下面，这是我的立场、论点、15 个 vocab、10 个 sentence pattern、开头段和结尾段写法。帮我清理、翻译、加语法讲解，排成 PDF。题目放最前面，白底黑字，最多三种荧光笔，不要封面和额外说明。

skill 会按固定顺序处理，并检查：

- 题目是否在开头
- 每个英文段落是否有对应翻译
- 每个句型是否标注省略号词性和主谓宾
- 是否出现“AI 指导”“教练”“Coach”等不该出现的字样
- 是否有断页、空白页、英文与翻译被拆开的情况

## 设计约束

| 项目 | 规则 |
|---|---|
| 纸张 | A4，白底黑字 |
| 标题 | 黄色荧光笔 |
| 小标题 | 绿色荧光笔 |
| 重点 | 粉色荧光笔，最多少量使用 |
| 封面 | 不要 |
| 目录 | 不要 |
| 额外说明 | 不要 |
| 英文翻译 | 每段英文后紧跟“译：” |
| 句型讲解 | 省略号词性 + 主语/谓语/宾语/从句 |
| 命名 | `HKDSE_<Topic>_<Type>.pdf` |

## 文件结构

```text
hkdse-writing-handout/
├── SKILL.md
├── README.md
├── LICENSE
├── assets/
│   ├── layout-reference.pdf
│   ├── layout-reference.html
│   └── layout.css
├── references/
│   └── layout-spec.md
├── scripts/
│   ├── render_pdf.py
│   └── check_pdf.py
└── docs/
    ├── index.html
    ├── preview-1.png
    ├── preview-2.png
    └── preview-3.png
```

## 本地生成与检查

```bash
python scripts/render_pdf.py input.html output.pdf
python scripts/check_pdf.py output.pdf
```

`render_pdf.py` 用 headless Chrome 把 HTML 打成 PDF；`check_pdf.py` 检查页数、禁用字样、题目开头、翻译是否存在，以及是否有近空白页。

## 排版参考

- [12 页排版参考 PDF](assets/layout-reference.pdf)
- [参考 HTML](assets/layout-reference.html)
- [样式表](assets/layout.css)

参考 PDF 只用于看排版、字号、间距和断页行为；不要照抄它的题目内容。

## License

MIT
