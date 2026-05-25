# MongoDB - 数据库参考

* * *

**正如在 MongoDB 关系的最后一章中看到的，为了在 MongoDB 中实现规范化的数据库结构，我们使用引用关系（**也称为**手动引用）**的概念，其中我们手动将引用文档的 id 存储在其他文档中。但是，如果文档包含来自不同集合的引用，我们可以使用**MongoDB DBRefs**。

## DBRefs 与手动参考

作为一个示例场景，我们将使用 DBRefs 而不是手动引用，请考虑一个数据库，我们在不同的集合（address_home、address_office、address_mailing 等）中存储不同类型的地址（家庭、办公室、邮寄等）。现在，当**用户**集合的文档引用地址时，它还需要根据地址类型指定要查找的集合。在文档引用来自多个集合的文档的情况下，我们应该使用 DBRefs。

## 使用 DBRef

DBRefs 中有三个字段 -

*   **$ref** - 该字段指定引用文档的集合

*   **$id** - 该字段指定引用文档的 _id 字段

*   **$db** - 这是一个可选字段，包含引用文档所在的数据库的名称

考虑一个具有 DBRef 字段**地址的**示例用户文档，如代码片段所示 -

```
{
   "_id":ObjectId("53402597d852426020000002"),
   "address": {
   "$ref": "address_home",
   "$id": ObjectId("534009e4d852427820000002"),
   "$db": "tutorialspoint"},
   "contact": "987654321",
   "dob": "01-01-1991",
   "name": "Tom Benzamin"
}

```

这里的地址DBRef字段指定引用的地址文档位于**tutorialspoint数据库下****的****address_home**集合中，并且ID为534009e4d852427820000002。

 **以下代码动态地在**$ref**参数指定的集合中（在我们的例子中**是 address_home ）查找 ID 由 DBRef 中的****$id**参数指定的文档。

```
>var user = db.users.findOne({"name":"Tom Benzamin"})
>var dbRef = user.address
>db[dbRef.$ref].findOne({"_id":(dbRef.$id)})

```

**上面的代码返回address_home**集合中存在的以下地址文档-

```
{
   "_id" : ObjectId("534009e4d852427820000002"),
   "building" : "22 A, Indiana Apt",
   "pincode" : 123456,
   "city" : "Los Angeles",
   "state" : "California"
}

```**