# SQLite - 注入

* * *

如果您通过网页获取用户输入并将其插入到 SQLite 数据库中，则您可能会面临称为 SQL 注入的安全问题。在本章中，您将了解如何帮助防止这种情况发生并帮助您保护脚本和 SQLite 语句。

注入通常发生在您要求用户输入（例如他们的姓名）时，他们给您的不是姓名，而是一条 SQLite 语句，您将在不知不觉中在数据库上运行该语句。

永远不要相信用户提供的数据，仅在验证后处理该数据；通常，这是通过模式匹配来完成的。在以下示例中，用户名仅限于字母数字字符加下划线，长度限制在 8 到 20 个字符之间 - 根据需要修改这些规则。

```
if (preg_match("/^\w{8,20}$/", $_GET['username'], $matches)){
   $db = new SQLiteDatabase('filename');
   $result = @$db->query("SELECT * FROM users WHERE username = $matches[0]");
} else {
   echo "username not accepted";
}

```

为了演示这个问题，请考虑以下摘录 -

```
$name = "Qadir'; DELETE FROM users;";
@$db->query("SELECT * FROM users WHERE username = '{$name}'");

```

该函数调用应该从用户表中检索一条记录，其中名称列与用户指定的名称相匹配。正常情况下，**$name**仅包含字母数字字符，可能还包含空格，例如字符串 ilia。然而在这种情况下，通过向 $name 附加一个全新的查询，对数据库的调用会变成一场灾难：注入的 DELETE 查询会删除用户的所有记录。

有些数据库接口不允许查询堆栈或在单个函数调用中执行多个查询。如果您尝试堆叠查询，则调用会失败，但 SQLite 和 PostgreSQL 会愉快地执行堆叠查询，执行一个字符串中提供的所有查询，并产生严重的安全问题。

## 防止SQL注入

您可以在 PERL 和 PHP 等脚本语言中巧妙地处理所有转义字符。编程语言 PHP 提供了函数**string sqlite_escape_string()**来转义 SQLite 特有的输入字符。

```
if (get_magic_quotes_gpc()) {
   $name = sqlite_escape_string($name);
}
$result = @$db->query("SELECT * FROM users WHERE username = '{$name}'");

```

尽管编码可以安全地插入数据，但它会导致查询中的简单文本比较和**LIKE子句无法用于包含二进制数据的列。**

**注意**：**addslashes()**不应该用来引用 SQLite 查询的字符串；检索数据时会导致奇怪的结果。