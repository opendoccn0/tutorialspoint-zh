# MongoDB - 更新文档

* * *

MongoDB 的**update()**和**save()**方法用于将文档更新到集合中。update() 方法更新现有文档中的值，而 save() 方法用 save() 方法中传递的文档替换现有文档。

## MongoDB Update() 方法

update() 方法更新现有文档中的值。

### 句法

**update()**方法的基本语法如下 -

```
>db.COLLECTION_NAME.update(SELECTION_CRITERIA, UPDATED_DATA)

```

### 例子

考虑 mycol 集合具有以下数据。

```
{ "_id" : ObjectId(5983548781331adf45ec5), "title":"MongoDB Overview"}
{ "_id" : ObjectId(5983548781331adf45ec6), "title":"NoSQL Overview"}
{ "_id" : ObjectId(5983548781331adf45ec7), "title":"Tutorials Point Overview"}

```

以下示例将为标题为“MongoDB 概述”的文档设置新标题“新 MongoDB 教程”。

```
>db.mycol.update({'title':'MongoDB Overview'},{$set:{'title':'New MongoDB Tutorial'}})
WriteResult({ "nMatched" : 1, "nUpserted" : 0, "nModified" : 1 })
>db.mycol.find()
{ "_id" : ObjectId(5983548781331adf45ec5), "title":"New MongoDB Tutorial"}
{ "_id" : ObjectId(5983548781331adf45ec6), "title":"NoSQL Overview"}
{ "_id" : ObjectId(5983548781331adf45ec7), "title":"Tutorials Point Overview"}
>

```

默认情况下，MongoDB 将仅更新单个文档。要更新多个文档，您需要将参数“multi”设置为 true。

```
>db.mycol.update({'title':'MongoDB Overview'},
   {$set:{'title':'New MongoDB Tutorial'}},{multi:true})

```

## MongoDB Save() 方法

save **()**方法用 save() 方法中传递的新文档替换现有文档。

### 句法

**MongoDB save()**方法的基本语法如下所示 -

```
>db.COLLECTION_NAME.save({_id:ObjectId(),NEW_DATA})

```

### 例子

以下示例将用 _id '5983548781331adf45ec5' 替换文档。

```
>db.mycol.save(
   {
      "_id" : ObjectId("507f191e810c19729de860ea"), 
		"title":"Tutorials Point New Topic",
      "by":"Tutorials Point"
   }
)
WriteResult({
	"nMatched" : 0,
	"nUpserted" : 1,
	"nModified" : 0,
	"_id" : ObjectId("507f191e810c19729de860ea")
})
>db.mycol.find()
{ "_id" : ObjectId("507f191e810c19729de860e6"), "title":"Tutorials Point New Topic",
   "by":"Tutorials Point"}
{ "_id" : ObjectId("507f191e810c19729de860e6"), "title":"NoSQL Overview"}
{ "_id" : ObjectId("507f191e810c19729de860e6"), "title":"Tutorials Point Overview"}
>

```

## MongoDB findOneAndUpdate() 方法

findOneAndUpdate **()**方法更新现有文档中的值。

### 句法

**findOneAndUpdate()**方法的基本语法如下 -

```
>db.COLLECTION_NAME.findOneAndUpdate(SELECTIOIN_CRITERIA, UPDATED_DATA)

```

### 例子

假设我们创建了一个名为 empDetails 的集合并在其中插入了三个文档，如下所示 -

```
> db.empDetails.insertMany(
	[
		{
			First_Name: "Radhika",
			Last_Name: "Sharma",
			Age: "26",
			e_mail: "radhika_sharma.123@gmail.com",
			phone: "9000012345"
		},
		{
			First_Name: "Rachel",
			Last_Name: "Christopher",
			Age: "27",
			e_mail: "Rachel_Christopher.123@gmail.com",
			phone: "9000054321"
		},
		{
			First_Name: "Fathima",
			Last_Name: "Sheik",
			Age: "24",
			e_mail: "Fathima_Sheik.123@gmail.com",
			phone: "9000054321"
		}
	]
)

```

以下示例更新名为“Radhika”的文档的年龄和电子邮件值。

```
> db.empDetails.findOneAndUpdate(
	{First_Name: 'Radhika'},
	{ $set: { Age: '30',e_mail: 'radhika_newemail@gmail.com'}}
)
{
	"_id" : ObjectId("5dd6636870fb13eec3963bf5"),
	"First_Name" : "Radhika",
	"Last_Name" : "Sharma",
	"Age" : "30",
	"e_mail" : "radhika_newemail@gmail.com",
	"phone" : "9000012345"
}

```

## MongoDB updateOne() 方法

此方法更新与给定过滤器匹配的单个文档。

### 句法

updateOne() 方法的基本语法如下 -

```
>db.COLLECTION_NAME.updateOne(<filter>, <update>)

```

### 例子

```
> db.empDetails.updateOne(
	{First_Name: 'Radhika'},
	{ $set: { Age: '30',e_mail: 'radhika_newemail@gmail.com'}}
)
{ "acknowledged" : true, "matchedCount" : 1, "modifiedCount" : 0 }
>

```

## MongoDB updateMany() 方法

updateMany() 方法更新与给定过滤器匹配的所有文档。

### 句法

updateMany() 方法的基本语法如下 -

```
>db.COLLECTION_NAME.update(<filter>, <update>)

```

### 例子

```
> db.empDetails.updateMany(
	{Age:{ $gt: "25" }},
	{ $set: { Age: '00'}}
)
{ "acknowledged" : true, "matchedCount" : 2, "modifiedCount" : 2 }

```

如果使用 find 方法检索文档的内容，您可以看到更新的值，如下所示 -

```
> db.empDetails.find()
{ "_id" : ObjectId("5dd6636870fb13eec3963bf5"), "First_Name" : "Radhika", "Last_Name" : "Sharma", "Age" : "00", "e_mail" : "radhika_newemail@gmail.com", "phone" : "9000012345" }
{ "_id" : ObjectId("5dd6636870fb13eec3963bf6"), "First_Name" : "Rachel", "Last_Name" : "Christopher", "Age" : "00", "e_mail" : "Rachel_Christopher.123@gmail.com", "phone" : "9000054321" }
{ "_id" : ObjectId("5dd6636870fb13eec3963bf7"), "First_Name" : "Fathima", "Last_Name" : "Sheik", "Age" : "24", "e_mail" : "Fathima_Sheik.123@gmail.com", "phone" : "9000054321" }
>

```