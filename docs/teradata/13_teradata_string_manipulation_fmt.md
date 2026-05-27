# Teradata - 字符串操作

* * *

Teradata 提供了多个函数来操作字符串。这些功能与 ANSI 标准兼容。

| 先生编号 | 字符串函数及说明 |
| :--- | :--- |
| 1 | `||` 将字符串连接在一起 |
| 2 | `SUBSTRING` 提取字符串的一部分（Teradata 扩展） |
| 3 | `SUBSTR` 提取字符串的一部分（ANSI 标准） |
| 4 | `POSITION` 定位字符串中字符的位置（Teradata 扩展） |
| 5 | `POSITION` 定位字符串中字符的位置（ANSI 标准） |
| 6 | `TRIM` 修剪字符串中的空格 |
| 7 | `UPPER` 将字符串转换为大写 |
| 8 | `LOWER` 将字符串转换为小写 |

## 例子

下表列出了一些字符串函数及其结果。

| 字符串函数 | 结果 |
| :--- | :--- |
| `SELECT SUBSTRING('仓库' FROM 1 FOR 4)` | 洁具 |
| `SELECT SUBSTR('仓库',1,4)` | 洁具 |
| `SELECT '数据' \|\| ' ' \|\| '仓库'` | 数据仓库 |
| `SELECT UPPER('数据')` | 数据 |
| `SELECT LOWER('数据')` | 数据 |