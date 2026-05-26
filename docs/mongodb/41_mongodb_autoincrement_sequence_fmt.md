# MongoDB - 自动递增序列

MongoDB 不具备像 SQL 数据库那样开箱即用的自动增量功能。默认情况下，它使用 `_id` 字段的12字节ObjectId作为主键来唯一标识文档。但是，在某些情况下，我们可能希望 `_id` 字段具有除 ObjectId 之外的一些自动递增值。

由于这不是 MongoDB 中的默认功能，因此我们将按照 MongoDB 文档的建议，使用计数器集合以编程方式实现此功能。

## 使用计数器收集

请考虑以下 `产品` 文档。我们希望 `_id` 字段是一个从 1,2,3,4 到 n 的自动递增整数序列。

```json
{
  "_id":1,
  "product_name": "Apple iPhone",
  "category": "mobiles"
}
```

为此，创建一个 `计数器` 集合，它将跟踪所有序列字段的最后一个序列值。

```javascript
>db.createCollection("counters")
```

现在，我们将在 `counters` 集合中插入以下文档，并以 `Productid` 作为键。

```javascript
> db.counters.insert({
	"_id":"productid",
	"sequence_value": 0
})
WriteResult({ "nInserted" : 1 })
>
```

字段 `sequence_value` 跟踪序列的最后一个值。

使用以下代码将此序列文档插入到计数器集合中。

```javascript
>db.counters.insert({_id:"productid",sequence_value:0})
```

## 创建 JavaScript 函数

现在，我们将创建一个函数 `getNextSequenceValue`，它将序列名称作为输入，将序列号加 1 并返回更新后的序列号。在我们的例子中，序列名称是 `productid`。

```javascript
>function getNextSequenceValue(sequenceName){
   var sequenceDocument = db.counters.findAndModify({
      query:{_id: sequenceName },
      update: {$inc:{sequence_value:1}},
      new:true
   });
   return sequenceDocument.sequence_value;
}
```

## 使用 JavaScript 函数

现在，我们将在创建新文档并将返回的序列值分配为文档的 `_id` 字段时使用函数 `getNextSequenceValue`。

使用以下代码插入两个示例文档。

```javascript
>db.products.insert({
   "_id":getNextSequenceValue("productid"),
   "product_name":"Apple iPhone",
   "category":"mobiles"
})
>db.products.insert({
   "_id":getNextSequenceValue("productid"),
   "product_name":"Samsung S3",
   "category":"mobiles"
})
```

如您所见，我们使用 `getNextSequenceValue` 函数来设置 `_id` 字段的值。

为了验证功能，让我们使用 `find` 命令获取文档。

```javascript
>db.products.find()
```

上面的查询返回以下具有自动递增 `_id` 字段的文档。

```json
{ "_id" : 1, "product_name" : "Apple iPhone", "category" : "mobiles"}
{ "_id" : 2, "product_name" : "Samsung S3", "category" : "mobiles" }
```