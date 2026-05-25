# MongoDB - 对记录进行排序

* * *

在本章中，我们将学习如何在 MongoDB 中对记录进行排序。

## sort() 方法

要对 MongoDB 中的文档进行排序，需要使用**sort()**方法。该方法接受包含字段列表及其排序顺序的文档。使用 1 和 -1 指定排序顺序。1 用于升序，-1 用于降序。

### 句法

**sort()**方法的基本语法如下 -

```
>db.COLLECTION_NAME.find().sort({KEY:1})

```

### 例子

考虑集合 myycol 具有以下数据。

```
{_id : ObjectId("507f191e810c19729de860e1"), title: "MongoDB Overview"}
{_id : ObjectId("507f191e810c19729de860e2"), title: "NoSQL Overview"}
{_id : ObjectId("507f191e810c19729de860e3"), title: "Tutorials Point Overview"}

```

以下示例将显示按标题降序排列的文档。

```
>db.mycol.find({},{"title":1,_id:0}).sort({"title":-1})
{"title":"Tutorials Point Overview"}
{"title":"NoSQL Overview"}
{"title":"MongoDB Overview"}
>

```

请注意，如果您不指定排序首选项，则**sort()**方法将以升序显示文档。