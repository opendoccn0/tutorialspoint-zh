# MongoDB - 删除文档

* * *

在本章中，我们将学习如何使用 MongoDB 删除文档。

## 移除()方法

MongoDB 的**remove()**方法用于从集合中删除文档。remove() 方法接受两个参数。一是删除标准，二是 justOne 标志。

*   **删除标准**- （可选）根据文档的删除标准将被删除。

*   **justOne** - （可选）如果设置为 true 或 1，则仅删除一个文档。

### 句法

**remove()**方法的基本语法如下 -

```
>db.COLLECTION_NAME.remove(DELLETION_CRITTERIA)

```

### 例子

考虑 mycol 集合具有以下数据。

```
{_id : ObjectId("507f191e810c19729de860e1"), title: "MongoDB Overview"},
{_id : ObjectId("507f191e810c19729de860e2"), title: "NoSQL Overview"},
{_id : ObjectId("507f191e810c19729de860e3"), title: "Tutorials Point Overview"}

```

以下示例将删除标题为“MongoDB Overview”的所有文档。

```
>db.mycol.remove({'title':'MongoDB Overview'})
WriteResult({"nRemoved" : 1})
> db.mycol.find()
{"_id" : ObjectId("507f191e810c19729de860e2"), "title" : "NoSQL Overview" }
{"_id" : ObjectId("507f191e810c19729de860e3"), "title" : "Tutorials Point Overview" }

```

## 仅删除一个

如果有多条记录，并且只想删除第一条记录，则在**remove()方法中设置****justOne**参数。

 **```
>db.COLLECTION_NAME.remove(DELETION_CRITERIA,1)

```

## 删除所有文档

如果您不指定删除条件，那么 MongoDB 将从集合中删除整个文档。**这相当于 SQL 的 truncate 命令。**

```
> db.mycol.remove({})
WriteResult({ "nRemoved" : 2 })
> db.mycol.find()
>

```**