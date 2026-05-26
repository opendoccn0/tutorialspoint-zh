# Peewee - SQL 函数

美国国家标准协会 (ANSI) 结构化查询语言 (SQL) 标准定义了许多 SQL 函数。

像下面这样的聚合函数在 Peewee 中很有用。

*   `AVG()` - 返回平均值。
*   `COUNT()` - 返回行数。
*   `FIRST()` - 返回第一个值。
*   `LAST()` - 返回最后一个值。
*   `MAX()` - 返回最大值。
*   `MIN()` - 返回最小值。
*   `SUM()` - 返回总和。

为了实现这些 SQL 函数，Peewee 有一个 SQL 辅助函数 `fn()`。在上面的示例中，我们使用它来查找每个城市的记录数。

以下示例构建一个使用 `SUM()` 函数的 `SELECT` 查询。

使用前面定义的模型中的账单和项目表，我们将显示账单表中输入的每个项目的数量总和。

## 项目表

包含数据的项目表如下 -

| ID | 项目名 | 价格 |
| --- | --- | --- |
| 1 | 笔记本电脑 | 25000 |
| 2 | 打印机 | 12000 |
| 3 | 路由器 | 4000 |

## 账单表

账单表如下 -

| ID | 商品编号 | 品牌ID | 数量 |
| --- | --- | --- | --- |
| 1 | 1 | 3 | 5 |
| 2 | 2 | 2 | 2 |
| 3 | 3 | 4 | 5 |
| 4 | 2 | 2 | 6 |
| 5 | 3 | 4 | 3 |
| 6 | 1 | 3 | 1 |

## 例子

我们在 `Bill` 和 `Item` 表之间创建联接，从 `Item` 表中选择项目名称，并从 `Bill` 表中选择数量总和。

```python
from peewee import *
db = SqliteDatabase('mydatabase.db')

class BaseModel(Model):
   class Meta:
      database = db

class Item(BaseModel):
   itemname = TextField()
   price = IntegerField()

class Brand(BaseModel):
   brandname = TextField()
   item = ForeignKeyField(Item, backref='brands')

class Bill(BaseModel):
   item = ForeignKeyField(Item, backref='bills')
   brand = ForeignKeyField(Brand, backref='bills')
   qty = DecimalField()

db.create_tables([Item, Brand, Bill])

qs = Bill.select(Item.itemname, fn.SUM(Bill.qty).alias('Sum')).join(Item).group_by(Item.itemname)
print(qs)
for q in qs:
   print("Item: {} sum: {}".format(q.item.itemname, q.Sum))

db.close()
```

上面的脚本执行以下 `SELECT` 查询 -

```sql
SELECT "t1"."itemname", SUM("t2"."qty") AS "Sum" FROM "bill" AS "t2" 
INNER JOIN "item" AS "t1" ON ("t2"."item_id" = "t1"."id") GROUP BY "t1"."itemname"
```

## 输出

因此，输出如下 -

```
Item: Laptop sum: 6
Item: Printer sum: 8
Item: Router sum: 8
```