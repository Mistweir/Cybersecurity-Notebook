# 注入

SQL 注入的训练顺序：**先判断类型，再选通道，最后谈绕过**。

| 笔记 | 关键点 |
|---|---|
| [SQL 注入：类型判断与选择](SQL注入-注入类型判断与选择.md) | 数字/字符、回显/盲注、报错/联合，先分类再动手 |
| [MySQL 联合查询：字段数与表名](MySQL联合查询注入-字段数判断与表名获取.md) | `ORDER BY` 猜字段、`UNION SELECT` 回显位、`information_schema` |
| [sqli-labs Less-1~3：联合查询](%5Bsqli-labs%20Less-1~3%5D联合查询注入.md) | 闭合方式、回显位、库名/表名/列名 |
| [sqli-labs Less-5~6：报错注入](%5Bsqli-labs%20Less-5~6%5Dupdatexml报错注入.md) | `updatexml`/`extractvalue` 的回显与长度限制 |
| [极客大挑战 2019 EasySQL](%5B极客大挑战%202019%5DEasySQL（编码问题）.md) | 编码/过滤下的 payload 变形 |
| [极客大挑战 2019 LoveSQL](%5B极客大挑战%202019%5DLoveSQL.md) | 联合查询的完整取数流程 |
| [强网杯 2019 随便注](%5B强网杯%202019%5D随便注.md) | 堆叠注入 / 预处理语句（待补） |
