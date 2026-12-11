# SQL 注入

## 基本流程

1. 判断字段数（`order by`）
2. 确认回显位（`union select`）
3. 查询库名、表名、列名、数据

## 判断字段数

```sql
?id=1' order by 1--+
```

- `order by n` 表示按第 n 列排序，序号超过实际字段数时页面会报错。
- 从 1 开始递增（或二分），报错前的最大序号就是字段数。
- `--+` 是注释：URL 中 `+` 会解码为空格，形成 `-- `，用于注释掉原 SQL 后面的内容。

## 联合查询获取表名

```sql
?id=-1' union select 1,2,group_concat(table_name) from information_schema.tables where table_schema=database()--+
```

- `union` 前后查询的字段数必须一致，否则不会回显。
- `id=-1` 让原查询返回空，页面只显示 `union` 的结果；`1,2` 用于判断哪一列会回显到页面。
- `information_schema.tables` 是 MySQL 自带的元数据表；`database()` 取当前库名，`group_concat()` 把多行结果合并成一行。

## 继续利用

- 查列名：把表换成 `information_schema.columns`
- 查数据：把 `group_concat(table_name)` 换成目标字段
- MySQL 中 `#` 也可作注释，但放在 URL 里要编码为 `%23`
