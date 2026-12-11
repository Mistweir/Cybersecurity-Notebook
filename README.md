# Cybersecurity Notebook

[![pages](https://github.com/Mistweir/Cybersecurity-Notebook/actions/workflows/pages.yml/badge.svg)](https://mistweir.github.io/Cybersecurity-Notebook/)
[![license: MIT](https://img.shields.io/badge/license-MIT-2dd4bf)](LICENSE)
[![notes](https://img.shields.io/badge/notes-20-818cf8)](靶场记录/)

> 一个 Web 安全学习者的实战笔记本：把靶场里的每一次绕过、每一条 payload、每一个踩过的坑，
> 整理成**能检索、能复现、能讲给别人听**的笔记。

在线站点：**<https://mistweir.github.io/Cybersecurity-Notebook/>**
（全文搜索 · 目录导航 · 深浅色 · 手机可读）

## 这是什么

这不是“题解合集”，而是一份按**攻击面**组织的学习地图：

- **靶场记录**：按注入、文件、命令执行、编码等方向归档，每篇尽量写清“为什么这样试”；
- **工具**：字典生成、编码转换等常用工具的最小可用笔记；
- 每篇笔记保留**原始 payload / 请求 / 回显**，方便复现时对照。

> 所有内容仅用于**授权环境**的学习与防御研究。请勿对未授权系统使用其中的技术。

## 目录

| 方向 | 内容 | 入口 |
|---|---|---|
| Web · 注入 | 联合查询、报错注入、类型判断、WAF/编码绕过 | [`靶场记录/01_Web/01_注入`](靶场记录/01_Web/01_注入/) |
| Web · 文件 | 文件包含（PHP 伪协议）、路径穿越 | [`靶场记录/01_Web/02_文件相关`](靶场记录/01_Web/02_文件相关/) |
| Web · 编码 | Unicode、URL 编码、二维码、ROT13 | [`靶场记录/01_Web/03_编码与字符集`](靶场记录/01_Web/03_编码与字符集/) |
| Web · 命令执行 | 管道符注入、参数注入 | [`靶场记录/01_Web/04_命令执行`](靶场记录/01_Web/04_命令执行/) |
| 工具箱 | 字典生成、社工密码、编码处理 | [`工具`](工具/) |

## 精选笔记

- [SQL 注入：类型判断与选择](靶场记录/01_Web/01_注入/SQL注入-注入类型判断与选择.md)
- [sqli-labs Less-1~3：联合查询注入](靶场记录/01_Web/01_注入/%5Bsqli-labs%20Less-1~3%5D联合查询注入.md)
- [sqli-labs Less-5~6：updatexml 报错注入](靶场记录/01_Web/01_注入/%5Bsqli-labs%20Less-5~6%5Dupdatexml报错注入.md)
- [PHP 伪协议与文件包含](靶场记录/01_Web/02_文件相关/%5BACTF2020%20新生赛%5DInclude（PHP伪协议）.md)
- [路径穿越：HCTF 2018 WarmUp](靶场记录/01_Web/02_文件相关/%5BHCTF%202018%5DWarmUp（路径穿越）.md)
- [Ping Ping Ping：管道符命令注入](靶场记录/01_Web/04_命令执行/Ping%20Ping%20Ping-管道符命令注入.md)

## 怎么读

**在线**：打开 <https://mistweir.github.io/Cybersecurity-Notebook/>，用顶部搜索框直接搜 payload、函数名或题目名。

**本地**：

```bash
git clone https://github.com/Mistweir/Cybersecurity-Notebook.git
cd Cybersecurity-Notebook
# 任意 Markdown 阅读器打开；或本地预览站点：
python site/build.py
# 打开 site/index.html
```

`site/build.py` 只用 Python 标准库，把全部笔记渲染成一个可搜索的单文件站点。

## 约定

- 每篇笔记尽量包含：**环境 / 目标 / 思路 / 关键 payload / 结果 / 修复视角**；
- 题目名保留原始来源，flag 与真实凭据一律不落库；
- 笔记是学习记录，不保证覆盖所有解法；欢迎 issue 指正。

## 许可

本仓库内容以 [MIT 许可证](LICENSE) 发布。题目名称、题面与靶场环境归各自平台/作者所有，
本仓库只保留个人解题过程与学习记录。
