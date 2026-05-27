# SQLAlchemy 核心 - 使用文本 SQL

SQLAlchemy 允许您仅使用字符串，适用于 SQL 已知且不强烈需要语句支持动态功能的情况。`text()` 构造用于编写基本不变地传递到数据库的文本语句。

它构造一个新的 `TextClause`，直接表示文本 SQL 字符串，如下面的代码所示：

```python
from sqlalchemy import text
t = text("SELECT * FROM students")
result = connection.execute(t)
```

`text()` 相对于普通字符串的优点是：

*   对绑定参数的后端中立支持
*   每条语句的执行选项
*   结果列键入

`text()` 函数需要指定冒号格式的绑定参数。无论数据库后端如何，它们都是一致的。为了发送参数值，我们将它们作为附加参数传递到 `execute()` 方法中。

## 使用绑定参数

以下示例在文本 SQL 中使用绑定参数：

```python
from sqlalchemy.sql import text
s = text("select students.name, students.lastname from students where students.name between :x and :y")
conn.execute(s, x = 'A', y = 'L').fetchall()
```

`text()` 函数构造 SQL 表达式如下：

```
select students.name, students.lastname from students where students.name between ? and ?
```

`x = 'A'` 和 `y = 'L'` 的值作为参数传递。结果是名称介于“A”和“L”之间的行列表：

```
[('Komal', 'Bhandari'), ('Abdul', 'Sattar')]
```

## 使用 `TextClause.bindparams()` 方法

`text()` 构造支持使用 `TextClause.bindparams()` 方法预先建立的绑定值。参数也可以明确输入如下：

```python
stmt = text("SELECT * FROM students WHERE students.name BETWEEN :x AND :y")

stmt = stmt.bindparams(
   bindparam("x", type_= String),
   bindparam("y", type_= String)
)

result = conn.execute(stmt, {"x": "A", "y": "L"})
```

## 在 `select()` 对象中使用 `text()` 片段

`text()` 函数也可以在 `select()` 对象内生成 SQL 片段，该对象接受 `text()` 对象作为参数。语句的“几何结构”由 `select()` 构造提供，而文本内容由 `text()` 构造提供。我们可以在无需引用任何预建立的 `Table` 元数据的情况下构建语句。

```python
from sqlalchemy.sql import select
s = select([text("students.name, students.lastname from students")]).where(text("students.name between :x and :y"))
conn.execute(s, x = 'A', y = 'L').fetchall()
```

## 使用 `and_()` 函数组合条件

您还可以使用 `and_()` 函数组合在 `text()` 函数的帮助下创建的 WHERE 子句中的多个条件。

```python
from sqlalchemy import and_
from sqlalchemy.sql import select
s = select([text("* from students")]) \
.where(
   and_(
      text("students.name between :x and :y"),
      text("students.id>2")
   )
)
conn.execute(s, x = 'A', y = 'L').fetchall()
```

上面的代码获取名称在“A”和“L”之间且 id 大于 2 的行。代码的输出如下：

```
[(3, 'Komal', 'Bhandari'), (4, 'Abdul', 'Sattar')]
```