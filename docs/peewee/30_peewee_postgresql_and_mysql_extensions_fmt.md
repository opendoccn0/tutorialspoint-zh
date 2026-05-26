# Peewee - PostgreSQL 和 MySQL 扩展

---

其他 PostgreSQL 功能由`playhouse.postgres_ext`模块中定义的帮助程序启用。该模块定义了`PostgresqlExtDatabase`类，并提供以下附加字段类型，专门用于声明要映射到 PostgreSQL 数据库表的模型。

## PostgreSQL 扩展的特点

Peewee 支持的 PostgreSQL 扩展的功能如下：

*   `ArrayField` 字段类型，用于存储数组。
*   `HStoreField` 字段类型，用于存储键/值对。
*   `IntervalField`字段类型，用于存储`timedelta`对象。
*   `JSONField`字段类型，用于存储JSON数据。
*   `BinaryJSONField` 字段类型为 `jsonb` JSON 数据类型。
*   `TSVectorField` 字段类型，用于存储全文搜索数据。
*   `DateTimeTZField` 字段类型，时区感知的日期时间字段。

该模块旨在提供其他 Postgres 特定功能：

*   `hstore` 支持。
*   服务器端游标。
*   全文搜索。

Postgres `hstore`是一个键：值存储，可以作为`HStoreField`类型的字段之一嵌入到表中。要启用 `hstore` 支持，请使用`register_hstore=True`参数创建数据库实例。

```python
db = PostgresqlExtDatabase('mydatabase', register_hstore=True)
```

使用一个`HStoreField`定义一个模型。

```python
class Vehicles(BaseExtModel):
   type = CharField()
   features = HStoreField()
```

创建一个模型实例如下：

```python
v = Vehicle.create(type='Car', specs={'mfg':'Maruti', 'Fuel':'Petrol', 'model':'Alto'})
```

访问 `hstore` 值：

```python
obj = Vehicle.get(Vehicle.id == v.id)
print(obj.features)
```

## MySQL 扩展

`playhouse.mysql_ext`模块中定义的`MySQLConnectorDatabase`提供了`MysqlDatabase`类的替代实现。它使用Python的DB-API兼容的官方`mysql-connector-python`连接器。

```python
from playhouse.mysql_ext import MySQLConnectorDatabase

db = MySQLConnectorDatabase('mydatabase', host='localhost', user='root', password='')
```