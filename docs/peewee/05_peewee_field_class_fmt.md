# Peewee - 野外课程

Model 类包含一个或多个属性，这些属性是 Peewee 中 `Field` 类的对象。基字段类不是直接实例化的。Peewee 为等效的 SQL 数据类型定义了不同的子类。

`Field` 类的构造函数具有以下参数 -

| 先生编号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `列名（字符串）`指定字段的列名称。 |
| 2 | `主键（布尔值）`字段是主键。 |
| 3 | `约束（列表）`应用于列的约束列表 |
| 4 | `选择（列表）`映射列值以显示标签的二元组的迭代。 |
| 5 | `空（布尔值）`字段允许 `NULL`。 |
| 6 | `索引（布尔值）`在字段上创建索引。 |
| 7 | `唯一（布尔）`在字段上创建唯一索引。 |
| 8 | `默认`默认值。 |
| 9 | `排序规则（str）`字段的排序规则名称。 |
| 10 | `帮助文本 (str)`用于字段、元数据目的的帮助文本。 |
| 11 | `详细名称 (str)`用于字段、元数据目的的详细名称。 |

`Field` 类的子类映射到各种数据库中相应的数据类型，即 SQLite、PostgreSQL、MySQL 等。

## 数值字段类

Peewee 中的数字字段类如下 -

| 先生编号 | 字段类别和描述 |
| :--- | :--- |
| 1 | `IntegerField` 用于存储整数的字段类。 |
| 2 | `BigIntegerField` 用于存储大整数的字段类（分别映射到 SQLite、PostegreSQL 和 MySQL 中的 `integer`、`bigint` 和 `bigint` 类型）。 |
| 3 | `SmallIntegerField` 用于存储小整数的字段类（如果数据库支持）。 |
| 4 | `FloatField` 用于存储浮点数的字段类对应于实际数据类型。 |
| 5 | `DoubleField` 用于存储双精度浮点数的字段类映射到相应 SQL 数据库中的等效数据类型。 |
| 6 | `DecimalField` 用于存储十进制数字的字段类。参数如下 - <br>• `max_digits` (int) – 要存储的最大数字。<br>• `decimal_places` (int) – 最大精度。<br>• `auto_round` (bool) – 自动舍入值。 |

## 文本字段

Peewee 中可用的文本字段如下 -

| 先生编号 | 字段和描述 |
| :--- | :--- |
| 1 | `CharField` 用于存储字符串的字段类。最多 255 个字符。等效的 SQL 数据类型是 `varchar`。 |
| 2 | `FixedCharField` 用于存储固定长度字符串的字段类。 |
| 3 | `TextField` 用于存储文本的字段类。映射到 SQLite 和 PostgreSQL 中的 `TEXT` 数据类型以及 MySQL 中的长文本。 |

## 二进制字段

Peewee 中的二进制字段解释如下 -

| 先生编号 | 字段和描述 |
| :--- | :--- |
| 1 | `BlobField` 用于存储二进制数据的字段类。 |
| 2 | `BitField` 用于在 64 位整数列中存储选项的字段类。 |
| 3 | `BigBitField` 用于在二进制大对象 (BLOB) 中存储任意大位图的字段类。该字段将根据需要增加底层缓冲区。 |
| 4 | `UUIDField` 用于存储通用唯一标识符 (UUID) 对象的字段类。映射到 Postgres 中的 `UUID` 类型。SQLite 和 MySQL 没有 `UUID` 类型，它存储为 `VARCHAR`。 |

## 日期和时间字段

Peewee 中的日期和时间字段如下 -

| 先生编号 | 字段和描述 |
| :--- | :--- |
| 1 | `DateTimeField` 用于存储 `datetime.datetime` 对象的字段类。接受特殊的参数字符串格式，可以使用该格式对日期时间进行编码。 |
| 2 | `DateField` 用于存储 `datetime.date` 对象的字段类。接受特殊的参数字符串格式来编码日期。 |
| 3 | `TimeField` 用于存储 `datetime.time` 对象的字段类接受特殊的参数格式以显示编码时间。 |

由于 SQLite 没有 `DateTime` 数据类型，因此该字段被映射为字符串。

## 外键字段

此类用于在两个模型中建立外键关系，从而在数据库中的相应表中建立外键关系。此类使用以下参数实例化 -

| 先生编号 | 字段和描述 |
| :--- | :--- |
| 1 | `模型（模型）`型号可供参考。如果设置为 `self`，则它是自引用外键。 |
| 2 | `场（场）`模型上引用的字段（默认为主键）。 |
| 3 | `反向引用 (str)`用于反向引用的访问器名称。`+` 禁用反向引用访问器。 |
| 4 | `on_delete (str)`关于删除操作。 |
| 5 | `on_update（str）`更新操作。 |
| 6 | `惰性加载（布尔值）`当访问外键字段属性时，获取相关对象。如果为 `FALSE`，访问外键字段将返回存储在外键列中的值。 |

### 例子

这是 `ForeignKeyField` 的示例。

```python
from peewee import *

db = SqliteDatabase('mydatabase.db')
class Customer(Model):
   id=IntegerField(primary_key=True)
   name = TextField()
   address = TextField()
   phone = IntegerField()
   class Meta:
      database=db
      db_table='Customers'

class Invoice(Model):
   id=IntegerField(primary_key=True)
   invno=IntegerField()
   amount=IntegerField()
   custid=ForeignKeyField(Customer, backref='Invoices')
   class Meta:
      database=db
      db_table='Invoices'

db.create_tables([Customer, Invoice])
```

执行上述脚本时，将运行以下 SQL 查询 -

```sql
CREATE TABLE Customers (
   id INTEGER NOT NULL
   PRIMARY KEY,
   name TEXT NOT NULL,
   address TEXT NOT NULL,
   phone INTEGER NOT NULL
);
CREATE TABLE Invoices (
   id INTEGER NOT NULL
   PRIMARY KEY,
   invno INTEGER NOT NULL,
   amount INTEGER NOT NULL,
   custid_id INTEGER NOT NULL,
   FOREIGN KEY (
      custid_id
   )
   REFERENCES Customers (id)
);
```

在 SQLiteStuidio GUI 工具中验证时，表结构如下所示 -

![外键字段](img/a1963165e8b18fe7b4944b37809f74c5.png) ![SQLite Studio GUI 工具](img/41134638ee3ff60d5db59be5ea6d8649.png)

## 其他字段类型

Peewee 中的其他字段类型包括 -

| 先生编号 | 字段和描述 |
| :--- | :--- |
| 1 | `IPAddressField` 用于有效存储 IPv4 地址（作为整数）的字段类。 |
| 2 | `BooleanField` 用于存储布尔值的字段类。 |
| 3 | `AutoField` 用于存储自增主键的字段类。 |
| 4 | `IdentityField` 用于使用新的 Postgres 10 `IDENTITY` 列类型存储自动递增主键的字段类。 |