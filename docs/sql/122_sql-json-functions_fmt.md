# SQL-JSON 函数

JSON（JavaScript 对象表示法）是一种用于交换数据的简单格式。它是自描述的，可以用任何语言理解，并且与语言无关。它充当 XML 的替代品。JSON是目前流行的数据传输标准。

现代服务返回的数据是 JSON 文本。SQL Server JSON是数据开发人员在SQL中返回JSON的需求。SQL Server 中的内置 JSON 支持与本机 JSON 类型不同。

### 功能一览

以下是返回有关 SQL 服务器中游标信息的标量函数列表 -
| 序号 | 功能说明 |
| --- | --- |
| 1 | [ISJSON](/sql/sql-json-functions-isjson.htm) 用于检查字符串的 JSON（JavaScript 对象表示法）语法的有效性。 |
| 2 | [JSON_OBJECT](/sql/sql-json-functions-json-object.htm) 用于根据计算参数的 SQL 表达式的结果创建 JSON 对象。 |
| 3 | [JSON_ARRAY](/sql/sql-json-functions-json-array.htm) 它接受一个表达式或以逗号分隔的表达式列表，并返回包含这些值的 JSON 数组。 |
| 4 | [JSON_VALUE](/sql/sql-json-functions-json-value.htm) 它接受 JSON 字符串并返回标量值。 |
| 5 | [JSON_QUERY](/sql/sql-json-functions-json-query.htm) 用于从 JSON 对象中提取数据。 |
| 6 | [JSON_MODIFY](/sql/sql-json-functions-json-modify.htm) 用于更改保存在 SQL Server 表列中的 JSON 数据。 |
| 7 | [JSON_PATH_EXISTS](/sql/sql-json-functions-json-path-exists.htm) 用于确定 JSON 字符串中是否存在特定的 JSON 路由。 |