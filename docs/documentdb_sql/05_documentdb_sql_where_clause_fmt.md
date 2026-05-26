# DocumentDB SQL WHERE 子句

## 概述

在本章中，我们将介绍 `WHERE` 子句，它与 `FROM` 子句一样也是可选的。它用于在获取源提供的 JSON 文档形式的数据时指定条件。任何 JSON 文档都必须将指定条件评估为“true”才能考虑结果。如果满足给定的条件，则它以 JSON 文档的形式返回特定数据。我们可以使用 `WHERE` 子句来过滤记录并仅获取必要的记录。

## 示例文档

在此示例中，我们将考虑相同的三个文档。以下是 `AndersenFamily` 文档。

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

让我们看一个使用 `WHERE` 子句的简单示例。

![WHERE 子句](img/9c6b53a536c2bfbde2c07c0952b6c406.png)

在此查询中，在 `WHERE` 子句中指定了条件 `f.id = "WakefieldFamily"`。

```sql
SELECT * 
FROM f  
WHERE f.id = "WakefieldFamily"
```

执行上述查询时，它将返回 `WakefieldFamily` 的完整 JSON 文档，如以下输出所示。

```json
[ 
   { 
      "id": "WakefieldFamily",
      "parents": [ 
         { 
            "familyName": "Wakefield", 
            "givenName": "Robin" 
         },
         { 
            "familyName": "Miller", 
            "givenName": "Ben" 
         } 
      ],
      "children": [ 
         { 
            "familyName": "Merriam", 
            "givenName": "Jesse", 
            "gender": "female", 
            "grade": 6,
            "pets": [ 
               { 
                  "givenName": "Charlie Brown", 
                  "type": "Dog" 
               },
               { 
                  "givenName": "Tiger", 
                  "type": "Cat" 
               },
               { 
                  "givenName": "Princess", 
                  "type": "Cat" 
               } 
            ] 
         },
         { 
            "familyName": "Miller", 
            "givenName": "Lisa", 
            "gender": "female", 
            "grade": 3,
            "pets": [ 
               { 
                  "givenName": "Jake", 
                  "type": "Snake" 
               } 
            ] 
         } 
      ],
      "location": { 
         "state": "NY", 
         "county": "Manhattan", 
         "city": "NY" 
      },
      "isRegistered": false, 
      "_rid": "Ic8LAJFujgECAAAAAAAAAA==", 
      "_ts": 1450541623, 
      "_self": "dbs/Ic8LAA==/colls/Ic8LAJFujgE=/docs/Ic8LAJFujgECAAAAAAAAAA==/", 
      "_etag": "\"00000500-0000-0000-0000-567582370000\"", 
      "_attachments": "attachments/" 
   } 
]
```