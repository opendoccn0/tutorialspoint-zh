# SQLite - GLOB 子句

SQLite `GLOB` 运算符用于仅将文本值与使用通配符的模式进行匹配。如果搜索表达式可以与模式表达式匹配，则 `GLOB` 运算符将返回 true，即 1。与 `LIKE` 运算符不同，`GLOB` 区分大小写，并且遵循 UNIX 语法来指定以下通配符。

* 星号 (`*`)
* 问号 (`?`)

星号 (`*`) 代表零个或多个数字或字符。问号 (`?`) 代表单个数字或字符。

## 句法

以下是 `*` 和 `?` 的基本语法。

```
SELECT FROM table_name
WHERE column GLOB 'XXXX*'
or 
SELECT FROM table_name
WHERE column GLOB '*XXXX*'
or
SELECT FROM table_name
WHERE column GLOB 'XXXX?'
or
SELECT FROM table_name
WHERE column GLOB '?XXXX'
or
SELECT FROM table_name
WHERE column GLOB '?XXXX?'
or
SELECT FROM table_name
WHERE column GLOB '????'
```

您可以使用 `AND` 或 `OR` 运算符组合 N 个条件。此处，`XXXX` 可以是任何数字或字符串值。

## 例子

下表列出了一些示例，显示 `WHERE` 部分具有带有“*”和“?”的不同 `GLOB` 子句运算符。

| 序号 | 声明及说明 |
|------|------------|
| 1 | `SALARY GLOB '200*'` 查找以 200 开头的任意值 |
| 2 | `SALARY GLOB '*200*'` 查找任意位置包含 200 的任意值 |
| 3 | `SALARY GLOB '?00*'` 查找第二个和第三个位置有 00 的任意值 |
| 4 | `SALARY GLOB '2??'` 查找以 2 开头且长度至少为 3 个字符的任意值 |
| 5 | `SALARY GLOB '*2'` 查找以 2 结尾的任意值 |
| 6 | `SALARY GLOB '?2*3'` 查找第二个位置有 2 且以 3 结尾的所有值 |
| 7 | `SALARY GLOB '2???3'` 查找以 2 开头并以 3 结尾的五位数字中的任意值 |

让我们举一个真实的例子，考虑具有以下记录的 `COMPANY` 表：

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
```

以下是一个示例，它将显示 `COMPANY` 表中的所有记录，其中 `AGE` 以 2 开头。

```
sqlite> SELECT * FROM COMPANY WHERE AGE  GLOB '2*';
```

这将产生以下结果。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
```

以下是一个示例，它将显示 `COMPANY` 表中的所有记录，其中 `ADDRESS` 的文本内有一个连字符 (`-`)：

```
sqlite> SELECT * FROM COMPANY WHERE ADDRESS  GLOB '*-*';
```

这将产生以下结果。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
4           Mark        25          Rich-Mond   65000.0
6           Kim         22          South-Hall  45000.0
```