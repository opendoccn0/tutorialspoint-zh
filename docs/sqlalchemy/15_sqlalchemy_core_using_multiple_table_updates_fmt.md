# 使用多个表更新

在上一章中，我们讨论了如何使用多个表。因此，我们在本章中更进一步学习`多个表更新`。

使用 SQLAlchemy 的表对象，可以在 `update()` 方法的 WHERE 子句中指定多个表。PostgreSQL 和 Microsoft SQL Server 支持引用多个表的 UPDATE 语句。这实现了`"UPDATE FROM"`语法，一次更新一个表。但是，可以直接在 WHERE 子句中的附加“FROM”子句中引用附加表。下面几行代码清楚地解释了`多表更新`的概念。

```python
stmt = students.update().\
values({
   students.c.name:'xyz',
   addresses.c.email_add:'abc@xyz.com'
}).\
where(students.c.id == addresses.c.id)
```

更新对象相当于以下 UPDATE 查询 -

```sql
UPDATE students 
SET email_add = :addresses_email_add, name = :name 
FROM addresses 
WHERE students.id = addresses.id
```

就 MySQL 方言而言，可以将多个表嵌入到单个 UPDATE 语句中，并用逗号分隔，如下所示 -

```python
stmt = students.update().\
   values(name = 'xyz').\
   where(students.c.id == addresses.c.id)
```

以下代码描述了生成的 UPDATE 查询 -

```sql
'UPDATE students SET name = :name 
FROM addresses 
WHERE students.id = addresses.id'
```

然而，SQLite 方言不支持 UPDATE 中的多表条件并显示以下错误 -

```
NotImplementedError: This backend does not support multiple-table criteria within UPDATE
```