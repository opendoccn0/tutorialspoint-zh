# PostgreSQL - 函数

* * *

PostgreSQL`函数`（也称为存储过程）允许您执行通常需要在数据库中的单个函数中进行多次查询和往返的操作。函数允许数据库重用，因为其他应用程序可以直接与您的存储过程交互，而不是中间层或重复的代码。

可以使用您选择的语言创建函数，例如 SQL、PL/pgSQL、C、Python 等。

## 句法

创建函数的基本语法如下 -

```sql
CREATE [OR REPLACE] FUNCTION function_name (arguments) 
RETURNS return_datatype AS $variable_name$
   DECLARE
      declaration;
      [...]
   BEGIN
      < function_body >
      [...]
      RETURN { variable_name | value }
   END; LANGUAGE plpgsql;
```

在哪里，

*   `function-name`指定函数的名称。
*   `[OR REPLACE]` 选项允许修改现有函数。
*   该函数必须包含`return`语句。
*   `RETURN`子句指定要从函数返回的数据类型。`return_datatype`可以是基本类型、复合类型或域类型，也可以引用表列的类型。
*   `函数体`包含可执行部分。
*   `AS`关键字用于创建独立函数。
*   `plpgsql`是实现该函数所用的语言的名称。这里，我们将这个选项用于 PostgreSQL，它可以是 `SQL`、`C`、`internal` 或用户定义的过程语言的名称。为了向后兼容，名称可以用单引号引起来。

## 例子

以下示例说明了创建和调用独立函数。此函数返回 `COMPANY` 表中的记录总数。我们将使用[/postgresql/company.sql](/postgresql/company.sql)表，其中包含以下记录 -

```sql
testdb# select * from COMPANY;
 id | name  | age | address   | salary
----+-------+-----+-----------+--------
  1 | Paul  |  32 | California|  20000
  2 | Allen |  25 | Texas     |  15000
  3 | Teddy |  23 | Norway    |  20000
  4 | Mark  |  25 | Rich-Mond |  65000
  5 | David |  27 | Texas     |  85000
  6 | Kim   |  22 | South-Hall|  45000
  7 | James |  24 | Houston   |  10000
(7 rows)
```

函数`totalRecords()`如下 -

```sql
CREATE OR REPLACE FUNCTION totalRecords ()
RETURNS integer AS $total$
declare
	total integer;
BEGIN
   SELECT count(*) into total FROM COMPANY;
   RETURN total;
END;
$total$ LANGUAGE plpgsql;
```

执行上述查询时，结果将是 -

```sql
testdb# CREATE FUNCTION
```

现在，让我们执行对此函数的调用并检查 `COMPANY` 表中的记录

```sql
testdb=# select totalRecords();
```

执行上述查询时，结果将是 -

```sql
 totalrecords
--------------
            7
(1 row)
```