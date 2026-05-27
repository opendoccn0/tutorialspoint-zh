# SQLAlchemy 核心 - 多个表删除

在本章中，我们将研究多表删除表达式，它与使用多表更新函数类似。

在许多 DBMS 方言中，`DELETE` 语句的 `WHERE` 子句中可以引用多个表。对于PG和MySQL，使用“`DELETE USING`”语法；对于SQL Server，使用“`DELETE FROM`”表达式指的是多个表。SQLAlchemy `delete()` 构造通过在 `WHERE` 子句中指定多个表来隐式支持这两种模式，如下所示 -

```
stmt = users.delete().\
   where(users.c.id == addresses.c.id).\
   where(addresses.c.email_address.startswith('xyz%'))
conn.execute(stmt)
```

在 PostgreSQL 后端，上述语句生成的 SQL 将呈现为 -

```
DELETE FROM users USING addresses
WHERE users.id = addresses.id
AND (addresses.email_address LIKE %(email_address_1)s || '%%')
```

如果此方法与不支持此`Behave`的数据库一起使用，编译器将引发`NotImplementedError`。