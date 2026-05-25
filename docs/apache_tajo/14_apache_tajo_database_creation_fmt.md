# Apache Tajo - 数据库创建

本节介绍 Tajo DDL 命令。Tajo 有一个名为`default`的内置数据库。

## 创建数据库语句

`CREATE DATABASE`是Tajo 中用于创建数据库的语句。该语句的语法如下：

```sql
CREATE DATABASE [IF NOT EXISTS] <database_name> 
```

例如：

```sql
default> create database if not exists test; 
```

上述查询将生成以下结果：

```sql
OK
```

数据库是 Tajo 中的命名空间。一个数据库可以包含多个具有唯一名称的表。

## 显示当前数据库

要检查当前数据库名称，请发出以下命令：

```sql
default> \c 
```

上述查询将生成以下结果：

```sql
You are now connected to database "default" as user “user1". 
default>  
```

## 连接到数据库

到目前为止，您已经创建了一个名为`test`的数据库。以下语法用于连接`test`数据库：

```sql
\c <database name> 
```

例如：

```sql
default> \c test 
```

上述查询将生成以下结果：

```sql
You are now connected to database "test" as user “user1”. 
test>
```

现在您可以看到从默认数据库到测试数据库的提示更改。

## 删除数据库

要删除数据库，请使用以下语法：

```sql
DROP DATABASE <database-name> 
```

例如：

```sql
test> \c default 
You are now connected to database "default" as user “user1". 
default> drop database test; 
```

上述查询将生成以下结果：

```sql
OK 
```