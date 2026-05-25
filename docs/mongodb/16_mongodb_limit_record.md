# MongoDB - 限制记录

* * *

在本章中，我们将学习如何使用 MongoDB 限制记录。

## Limit() 方法

要限制MongoDB中的记录，需要使用**limit()**方法。该方法接受一个数字类型参数，即要显示的文档数。

### 句法

**limit()**方法的基本语法如下 -

```
>db.COLLECTION_NAME.find().limit(NUMBER)

```

### 例子

考虑集合 myycol 具有以下数据。

```
{_id : ObjectId("507f191e810c19729de860e1"), title: "MongoDB Overview"},
{_id : ObjectId("507f191e810c19729de860e2"), title: "NoSQL Overview"},
{_id : ObjectId("507f191e810c19729de860e3"), title: "Tutorials Point Overview"}

```

以下示例在查询文档时仅显示两个文档。

```
>db.mycol.find({},{"title":1,_id:0}).limit(2)
{"title":"MongoDB Overview"}
{"title":"NoSQL Overview"}
>

```

如果您没有在**limit()**方法中指定 number 参数，那么它将显示集合中的所有文档。

## MongoDB Skip() 方法

除了limit()方法之外，还有一种方法**skip()**也接受数字类型参数，用于跳过文档的数量。

### 句法

**Skip()**方法的基本语法如下 -

```
>db.COLLECTION_NAME.find().limit(NUMBER).skip(NUMBER)

```

### 例子

以下示例将仅显示第二个文档。

```
>db.mycol.find({},{"title":1,_id:0}).limit(1).skip(1)
{"title":"NoSQL Overview"}
>

```

**请注意， skip()**方法的默认值为0。