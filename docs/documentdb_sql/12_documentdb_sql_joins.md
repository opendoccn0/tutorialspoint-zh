# DocumentDB SQL - 连接

* * *

在关系数据库中，Join 子句用于组合数据库中两个或多个表中的记录，在设计规范化模式时，跨表连接的需求非常重要。由于 DocumentDB 处理无模式文档的非规范化数据模型，因此 DocumentDB SQL 中的 JOIN 在逻辑上相当于“自连接”。

让我们像前面的示例一样考虑这三个文档。

以下是**AndersenFamily**文档。

```
{ 
   "id": "AndersenFamily", 
   "lastName": "Andersen", 

   "parents": [ 
      { "firstName": "Thomas", "relationship":  "father" }, 
      { "firstName": "Mary Kay", "relationship":  "mother" } 
   ],

   "children": [ 
      { 
         "firstName": "Henriette Thaulow", 
         "gender": "female", 
         "grade": 5, 
         "pets": [ { "givenName": "Fluffy", "type":  "Rabbit" } ] 
      } 
   ], 

   "location": { "state": "WA", "county": "King", "city": "Seattle" }, 
   "isRegistered": true 
}

```

以下是**史密斯家族的**文件。

```
{ 
   "id": "SmithFamily", 

   "parents": [ 
      { "familyName": "Smith", "givenName": "James" }, 
      { "familyName": "Curtis", "givenName": "Helen" } 
   ],

   "children": [ 
      {
         "givenName": "Michelle", 
         "gender": "female", 
         "grade": 1 
      },

      { 
         "givenName": "John", 
         "gender": "male", 
         "grade": 7,

         "pets": [ 
            { "givenName": "Tweetie", "type": "Bird" } 
         ] 
      } 
   ],

   "location": { 
      "state": "NY", 
      "county": "Queens", 
      "city": "Forest Hills" 
   },

   "isRegistered": true 
} 

```

以下是**WakefieldFamily**文档。

```
{ 
   "id": "WakefieldFamily", 

   "parents": [ 
      { "familyName": "Wakefield", "givenName": "Robin" }, 
      { "familyName": "Miller", "givenName": "Ben" } 
   ],

   "children": [ 
      { 
         "familyName": "Merriam", 
         "givenName": "Jesse", 
         "gender": "female", 
         "grade": 6,

         "pets": [ 
            { "givenName": "Charlie Brown", "type": "Dog" },
            { "givenName": "Tiger", "type": "Cat" }, 
            { "givenName": "Princess", "type": "Cat" } 
         ] 
      },

      { 
         "familyName": "Miller", 
         "givenName": "Lisa", 
         "gender": "female", 
         "grade": 3,

         "pets": [ 
            { "givenName": "Jake", "type": "Snake" } 
         ] 
      } 
   ], 

   "location": { "state": "NY", "county": "Manhattan", "city": "NY" }, 
   "isRegistered": false 
} 

```

让我们看一个示例来了解 JOIN 子句的工作原理。

![SQL 连接](img/52c196da33fcd3a1d511c536da3859b5.png)

以下是将根连接到子文档的查询。

```
SELECT f.id 
FROM Families f 
JOIN c IN f.children

```

执行上述查询时，将产生以下输出。

```
[ 
   { 
      "id": "WakefieldFamily" 
   },

   { 
      "id": "WakefieldFamily" 
   },

   { 
      "id": "SmithFamily" 
   },

   { 
      "id": "SmithFamily" 
   },

   { 
      "id": "AndersenFamily" 
   } 
]

```

在上面的示例中，连接位于文档根和子根之间，这在两个 JSON 对象之间生成叉积。以下是一些需要注意的事项 -

*   在 FROM 子句中，JOIN 子句是迭代器。

*   前两个文档 WakefieldFamily 和 SmithFamily 包含两个子项，因此结果集还包含叉积，该叉积为每个子项生成一个单独的对象。

*   第三个文档 AndersenFamily 仅包含一个子文档，因此只有一个对象与该文档对应。

让我们看一下同一个示例，但是这次我们还检索子名称，以便更好地理解 JOIN 子句。

![SQL 连接](img/c8e05e314ccd3bb54960ed3f19962cc4.png)

以下是将根连接到子文档的查询。

```
SELECT  
   f.id AS familyName, 
   c.givenName AS childGivenName, 
   c.firstName AS childFirstName 
FROM Families f  
JOIN c IN f.children

```

执行上述查询时，会产生以下输出。

```
[ 
   { 
      "familyName": "WakefieldFamily", 
      "childGivenName": "Jesse" 
   },

   { 
      "familyName": "WakefieldFamily", 
      "childGivenName": "Lisa" 
   },

   { 
      "familyName": "SmithFamily", 
      "childGivenName": "Michelle" 
   },

   { 
      "familyName": "SmithFamily", 
      "childGivenName": "John" 
   },

   { 
      "familyName": "AndersenFamily", 
      "childFirstName": "Henriette Thaulow" 
   } 
] 

```