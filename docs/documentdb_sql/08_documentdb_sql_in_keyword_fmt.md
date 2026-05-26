# DocumentDB SQL - In 关键字

## 概述

`IN` 关键字可用于检查指定值是否与列表中的任何值匹配。`IN` 运算符允许您在 `WHERE` 子句中指定多个值。`IN` 相当于链接多个 `OR` 子句。

## 示例文档

类似的三个文档被认为是在前面的示例中完成的。以下是 `AndersenFamily` 文档。

```json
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

以下是 `SmithFamily` 文档。

```json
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

以下是 `WakefieldFamily` 文档。

```json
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

## 查询示例

让我们看一个简单的例子。

![在关键词中](img/c278a293554f489126eeb00d282e76fe.png)

以下查询将检索 `familyName` 为“Smith”或“Wakefield”的数据。

```sql
SELECT * 
FROM Families.parents[0] f 
WHERE f.familyName IN ('Smith', 'Wakefield')
```

执行上述查询时，会产生以下输出。

```json
[ 
   { 
      "familyName": "Wakefield", 
      "givenName": "Robin" 
   },
   { 
      "familyName": "Smith", 
      "givenName": "James" 
   } 
]
```

让我们考虑另一个简单的示例，其中将检索 `id` 为“SmithFamily”或“AndersenFamily”之一的所有家庭文档。以下是查询。

```sql
SELECT * 
FROM Families  
WHERE Families.id IN ('SmithFamily', 'AndersenFamily')
```

执行上述查询时，会产生以下输出。

```json
[ 
   { 
      "id": "SmithFamily", 
      "parents": [ 
         { 
            "familyName": "Smith", 
            "givenName": "James" 
         },
         { 
            "familyName": "Curtis", 
            "givenName": "Helen"
         } 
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
               { 
                  "givenName": "Tweetie", 
                  "type": "Bird" 
               }  
            ] 
         } 
      ],
      "location": { 
         "state": "NY", 
         "county": "Queens", 
         "city": "Forest Hills" 
      },
      "isRegistered": true, 
      "_rid": "Ic8LAJFujgEDAAAAAAAAAA==", 
      "_ts": 1450541623, 
      "_self": "dbs/Ic8LAA==/colls/Ic8LAJFujgE=/docs/Ic8LAJFujgEDAAAAAAAAAA==/", 
      "_etag": "\"00000600-0000-0000-0000-567582370000\"", 
      "_attachments": "attachments/" 
   },
   { 
      "id": "AndersenFamily", 
      "lastName": "Andersen",
      "parents": [ 
         { 
            "firstName": "Thomas", 
            "relationship": "father"
         },
         { 
            "firstName": "Mary Kay", 
            "relationship": "mother" 
         } 
      ],
      "children": [ 
         { 
            "firstName": "Henriette Thaulow", 
            "gender": "female", 
            "grade": 5,
            "pets": [ 
               { 
                  "givenName": "Fluffy", 
                  "type": "Rabbit" 
               } 
            ] 
         } 
      ],
      "location": {      
         "state": "WA", 
         "county": "King", 
         "city": "Seattle"    
      },
      "isRegistered": true, 
      "_rid": "Ic8LAJFujgEEAAAAAAAAAA==", 
      "_ts": 1450541624, 
      "_self": "dbs/Ic8LAA==/colls/Ic8LAJFujgE=/docs/Ic8LAJFujgEEAAAAAAAAAA==/", 
      "_etag": "\"00000700-0000-0000-0000-567582380000\"", 
      "_attachments": "attachments/" 
   }
]
```