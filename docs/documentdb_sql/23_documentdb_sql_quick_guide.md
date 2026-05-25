# DocumentDB SQL - 快速指南

* * *

# DocumentDB SQL - 概述

DocumentDB 是在 Azure 上运行的 Microsoft 最新 NoSQL 文档数据库平台。在本教程中，我们将学习有关使用 DocumentDB 支持的特殊 SQL 版本查询文档的所有信息。

## NoSQL 文档数据库

DocumentDB是微软最新的NoSQL文档数据库，但是，当我们说NoSQL文档数据库时，NoSQL和文档数据库到底是什么意思呢？

*   SQL是Structured Query Language的缩写，是关系数据库的传统查询语言。SQL 通常被等同于关系数据库。

*   将NoSQL数据库视为非关系型数据库确实更有帮助，因此NoSQL实际上意味着非关系型。

有不同类型的 NoSQL 数据库，其中包括键值存储，例如 -

*   Azure 表存储
*   基于列的存储，例如 Cassandra
*   图数据库，例如 NEO4
*   文档数据库，例如 MongoDB 和 Azure DocumentDB

## 为什么使用 SQL 语法？

乍一看这可能很奇怪，但在 NoSQL 数据库 DocumentDB 中，我们使用 SQL 进行查询。如上所述，这是植根于 JSON 和 JavaScript 语义的 SQL 特殊版本。

*   SQL 只是一种语言，但它也是一种非常流行、丰富且富有表现力的语言。因此，使用某种 SQL 方言似乎是一个好主意，而不是想出一种全新的表达查询的方式，如果您想从数据库中获取文档，我们需要学习这种方式。

*   SQL是为关系型数据库设计的，而DocumentDB是非关系型文档数据库。DocumentDB 团队实际上已经针对文档数据库的非关系世界调整了 SQL 语法，这就是将 SQL 植根于 JSON 和 JavaScript 的含义。

*   该语言读起来仍然是熟悉的 SQL，但语义全部基于无模式 JSON 文档而不是关系表。在 DocumentDB 中，我们将使用 JavaScript 数据类型而不是 SQL 数据类型。我们会熟悉 SELECT、FROM、WHERE 等，但 JavaScript 类型仅限于数字和字符串、对象、数组、布尔值和 null 远远少于 SQL 数据类型的广泛范围。

*   同样，表达式被计算为 JavaScript 表达式，而不是某种形式的 T-SQL。例如，在非规范化数据的世界中，我们处理的不是行和列，而是具有包含嵌套数组和对象的层次结构的无模式文档。

## SQL 是如何工作的？

DocumentDB 团队通过多种创新方式回答了这个问题。其中很少列出如下 -

*   首先，假设您没有更改自动索引文档中每个属性的默认Behave，则可以在查询中使用点分符号来导航到任何属性的路径，无论它在文档中嵌套的深度如何。

*   您还可以执行文档内联接，其中嵌套数组元素与其父元素在文档中联接，其方式与在关系世界中的两个表之间执行联接的方式非常相似。

*   您的查询可以按原样从数据库返回文档，也可以根据所需的文档数据来投影任何自定义 JSON 形状。

*   DocumentDB 中的 SQL 支持许多常见运算符，包括 -

    *   算术和位运算

    *   AND 和 OR 逻辑

    *   相等和范围比较

    *   字符串连接

*   查询语言还支持许多内置函数。

# DocumentDB SQL - 选择子句

Azure 门户有一个查询资源管理器，可让我们针对 DocumentDB 数据库运行任何 SQL 查询。我们将使用查询资源管理器从最简单的查询开始，演示查询语言的许多不同功能和特性。

**步骤 1** - 打开 Azure 门户，然后在数据库边栏选项卡中单击“查询资源管理器”边栏选项卡。

![查询浏览器刀片](img/f667c11f72a7a17edb6ae3e5fcd5e547.png)

请记住，查询在集合范围内运行，因此查询资源管理器允许我们在此下拉列表中选择集合。我们将把它保留在包含这三个文档的 Families 集合中。让我们在这个例子中考虑这三个文档。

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

查询资源管理器将打开这个简单的查询 SELECT * FROM c，它只是从集合中检索所有文档。尽管它很简单，但它与关系数据库中的等效查询仍然有很大不同。

**步骤 2** - 在关系数据库中，SELECT * 表示返回 DocumentDB 中的所有列。这意味着您希望结果中的每个文档都按照数据库中存储的方式准确返回。

但是，当您选择特定的属性和表达式而不是简单地发出 SELECT * 时，您就会为结果中的每个文档投影一个您想要的新形状。

**步骤 3** - 单击“运行”执行查询并打开“结果”边栏选项卡。

![打开结果刀片](img/2a9a257eb2824c76a618bd19c695a42d.png)

可以看到，WakefieldFamily、SmithFamily 和 AndersonFamily 均被检索。

**以下是作为SELECT * FROM c**查询结果检索到的三个文档。

```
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
   }, 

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
               "givenName": "Fluffy", 
               "type": "Rabbit" 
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

但是，这些结果还包括系统生成的所有以下划线字符前缀的属性。

# DocumentDB SQL - From 子句

在本章中，我们将介绍 FROM 子句，它的工作方式与常规 SQL 中的标准 FROM 子句完全不同。

查询总是在特定集合的上下文中运行，并且不能跨集合内的文档进行连接，这让我们想知道为什么需要 FROM 子句。事实上，我们没有，但如果我们不包含它，那么我们就不会查询集合中的文档。

该子句的目的是指定查询必须操作的数据源。通常，整个集合是源，但也可以指定集合的​​子集。FROM <from_specation> 子句是可选的，除非稍后在查询中过滤或投影源。

让我们再看一下同一个例子。以下是**AndersenFamily**文档。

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

![韦克菲尔德家族](img/7e8c10c13ace8484d5ee2a133e873f98.png)

在上面的查询中，“ **SELECT * FROM c** ”表示整个 Families 集合是要枚举的源。

## 子文档

源也可以缩减为更小的子集。当我们只想检索每个文档中的子树时，子根可以成为源，如下例所示。

![子文档](img/d5149fc05bd763f81c404a097579179f.png)

当我们运行以下查询时 -

```
SELECT * FROM Families.parents

```

将检索以下子文档。

```
[ 
   [ 
      { 
         "familyName": "Wakefield", 
         "givenName": "Robin" 
      },

      { 
         "familyName": "Miller", 
         "givenName": "Ben" 
      } 
   ],

   [ 
      { 
         "familyName": "Smith", 
         "givenName": "James"
      },

      { 
         "familyName": "Curtis", 
         "givenName": "Helen" 
      } 
   ],

   [ 
      { 
         "firstName": "Thomas", 
         "relationship": "father" 
      },

      { 
         "firstName": "Mary Kay", 
         "relationship": "mother" 
      } 
   ] 
]

```

作为此查询的结果，我们可以看到仅检索了父子文档。

# DocumentDB SQL -Where 子句

在本章中，我们将介绍 WHERE 子句，它与 FROM 子句一样也是可选的。它用于在获取源提供的 JSON 文档形式的数据时指定条件。任何 JSON 文档都必须将指定条件评估为“true”才能考虑结果。如果满足给定的条件，则它以 JSON 文档的形式返回特定数据。我们可以使用 WHERE 子句来过滤记录并仅获取必要的记录。

在此示例中，我们将考虑相同的三个文档。以下是**AndersenFamily**文档。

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

让我们看一个使用 WHERE 子句的简单示例。

![WHERE 子句](img/9c6b53a536c2bfbde2c07c0952b6c406.png)

在此查询中，在 WHERE 子句中指定了 (WHERE f.id = "WakefieldFamily") 条件。

```
SELECT * 
FROM f  
WHERE f.id = "WakefieldFamily"

```

执行上述查询时，它将返回 WakefieldFamily 的完整 JSON 文档，如以下输出所示。

```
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

# DocumentDB SQL - 运算符

运算符是主要在 SQL WHERE 子句中用于执行操作（例如比较和算术运算）的保留字或字符。DocumentDB SQL 还支持各种标量表达式。最常用的是**二元和一元表达式**。

目前支持以下 SQL 运算符并可在查询中使用。

## SQL 比较运算符

以下是 DocumentDB SQL 语法中可用的所有比较运算符的列表。

| 编号 | 运算符和描述 |
| 1 | **=**检查两个操作数的值是否相等。如果是，则条件成立。 |
| 2 | **!=**检查两个操作数的值是否相等。如果值不相等，则条件成立。 |
| 3 | **<>**检查两个操作数的值是否相等。如果值不相等，则条件成立。 |
| 4 | **>**检查左操作数的值是否大于右操作数的值。如果是，则条件成立。 |
| 5 | **<**检查左操作数的值是否小于右操作数的值。如果是，则条件成立。 |
| 6 | **>=**检查左操作数的值是否大于或等于右操作数的值。如果是，则条件成立。 |
| 7 | **<=**检查左操作数的值是否小于或等于右操作数的值。如果是，则条件成立。 |

## SQL 逻辑运算符

以下是 DocumentDB SQL 语法中可用的所有逻辑运算符的列表。

| 编号 | 运算符和描述 |
| 1 | **和**AND 运算符允许 SQL 语句的 WHERE 子句中存在多个条件。 |
| 2 | **之间**BETWEEN 运算符用于在给定最小值和最大值的情况下搜索一组值内的值。 |
| 3 | **在**IN 运算符用于将值与已指定的文字值列表进行比较。 |
| 4 | **或者**OR 运算符用于组合 SQL 语句的 WHERE 子句中的多个条件。 |
| 5 | **不是**NOT 运算符反转了与其一起使用的逻辑运算符的含义。例如，NOT EXISTS、NOT BETWEEN、NOT IN 等。这是一个否定运算符。 |

## SQL 算术运算符

以下是 DocumentDB SQL 语法中可用的所有算术运算符的列表。

| 编号 | 运算符和描述 |
| 1 | **+****加法**- 添加运算符两侧的值。 |
| 2 | **-****减法**- 从左侧操作数中减去右侧操作数。 |
| 3 | *******乘法**- 将运算符两侧的值相乘。 |
| 4 | **/****除法**- 将左侧操作数除以右侧操作数。 |
| 5 | **%****模**- 将左侧操作数除以右侧操作数并返回余数。 |

我们还将在此示例中考虑相同的文档。以下是**AndersenFamily**文档。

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

让我们看一个在 WHERE 子句中使用比较运算符的简单示例。

![比较运算符](img/a73e21af2c8b80435ea249d2dff726bd.png)

在此查询中，在 WHERE 子句中指定了 (WHERE f.id = "WakefieldFamily") 条件，它将检索 id 等于 WakefieldFamily 的文档。

```
SELECT * 
FROM f  
WHERE f.id = "WakefieldFamily"

```

执行上述查询时，它将返回 WakefieldFamily 的完整 JSON 文档，如以下输出所示。

```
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

让我们看另一个示例，其中查询将检索成绩大于 5 的孩子数据。

```
SELECT * 
FROM Families.children[0] c 
WHERE (c.grade > 5)

```

执行上述查询时，它将检索以下子文档，如输出所示。

```
[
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
   } 
]

```

# DocumentDB SQL - Between 关键字

BETWEEN 关键字用于表达针对值范围的查询，就像 SQL 中一样。BETWEEN 可用于字符串或数字。在 DocumentDB 和 ANSI SQL 中使用 BETWEEN 的主要区别在于，您可以针对混合类型的属性表达范围查询。

例如，在某些文档中，您可能将“等级”作为数字，而在其他文档中，它可能是字符串。在这些情况下，两种不同类型的结果之间的比较是“未定义的”，并且该文档将被跳过。

让我们考虑前面示例中的三个文档。以下是**AndersenFamily**文档。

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

让我们看一个示例，其中查询返回第一个孩子的成绩在 1 到 5 之间（包含两者）的所有家庭文档。

![返还家庭文件](img/9e8b09b2dd9d12c36c93c3e73994222b.png)

以下是使用 BETWEEN 关键字和 AND 逻辑运算符的查询。

```
SELECT * 
FROM Families.children[0] c 
WHERE c.grade BETWEEN 1 AND 5

```

执行上述查询时，会产生以下输出。

```
[ 
   { 
      "givenName": "Michelle", 
      "gender": "female", 
      "grade": 1 
   }, 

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
]

```

要显示上一示例范围之外的成绩，请使用 NOT BETWEEN，如以下查询所示。

```
SELECT * 
FROM Families.children[0] c 
WHERE c.grade NOT BETWEEN 1 AND 5

```

当执行该查询时。它产生以下输出。

```
[ 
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
   }
]

```

# DocumentDB SQL - In 关键字

IN 关键字可用于检查指定值是否与列表中的任何值匹配。IN 运算符允许您在 WHERE 子句中指定多个值。IN 相当于链接多个 OR 子句。

类似的三个文档被认为是在前面的示例中完成的。以下是**AndersenFamily**文档。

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

让我们看一个简单的例子。

![在关键词中](img/c278a293554f489126eeb00d282e76fe.png)

以下查询将检索 familyName 为“Smith”或 Wakefield 的数据。

```
SELECT * 
FROM Families.parents[0] f 
WHERE f.familyName IN ('Smith', 'Wakefield')

```

执行上述查询时，会产生以下输出。

```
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

让我们考虑另一个简单的示例，其中将检索 id 为“SmithFamily”或“AndersenFamily”之一的所有家庭文档。以下是查询。

```
SELECT * 
FROM Families  
WHERE Families.id IN ('SmithFamily', 'AndersenFamily')

```

执行上述查询时，会产生以下输出。

```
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

# DocumentDB SQL - 值关键字

当您知道只返回单个值时，VALUE 关键字可以通过避免创建完整对象的开销来帮助生成更精简的结果集。VALUE 关键字提供了一种返回 JSON 值的方法。

让我们看一个简单的例子。

![值关键字](img/18b5d46d1c5fb6e98ac0d795fe2d8e92.png)

以下是使用 VALUE 关键字的查询。

```
SELECT VALUE "Hello World, this is DocumentDB SQL Tutorial"

```

执行此查询时，它返回标量“Hello World，这是 DocumentDB SQL 教程”。

```
[ 
   "Hello World, this is DocumentDB SQL Tutorial" 
]

```

在另一个示例中，让我们考虑前面示例中的三个文档。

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

以下是查询。

```
SELECT VALUE f.location 
FROM Families f

```

执行此查询时，它返回不带位置标签的地址。

```
[ 
   { 
      "state": "NY", 
      "county": "Manhattan", 
      "city": "NY" 
   }, 

   { 
      "state": "NY", 
      "county": "Queens", 
      "city": "Forest Hills" 
   },

   { 
      "state": "WA", 
      "county": "King", 
      "city": "Seattle" 
   } 
] 

```

如果我们现在指定不带 VALUE 关键字的相同查询，那么它将返回带有位置标签的地址。以下是查询。

```
SELECT f.location 
FROM Families f

```

执行此查询时，它会产生以下输出。

```
[ 
   { 
      "location": { 
         "state": "NY", 
         "county": "Manhattan", 
         "city": "NY" 
      } 
   }, 

   { 
      "location": { 
         "state": "NY", 
         "county": "Queens", 
         "city": "Forest Hills" 
      } 
   },

   { 
      "location": { 
         "state": "WA", 
         "county": "King", 
         "city": "Seattle" 
      } 
   } 
]

```

# DocumentDB SQL - Order By 子句

Microsoft Azure DocumentDB 支持使用 SQL over JSON 文档查询文档。您可以在查询中使用 ORDER BY 子句按数字和字符串对集合中的文档进行排序。该子句可以包含可选的 ASC/DESC 参数来指定必须检索结果的顺序。

我们将考虑与前面示例中相同的文档。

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

让我们看一个简单的例子。

![订购条款](img/d5edda0beecf8b3aac1fa69785a296d8.png)

以下是包含 ORDER BY 关键字的查询。

```
SELECT  f.id, f.children[0].givenName,f.children[0].grade  
FROM Families f  
ORDER BY f.children[0].grade

```

执行上述查询时，会产生以下输出。

```
[ 
   { 
      "id": "SmithFamily", 
      "givenName": "Michelle", 
      "grade": 1 
   },

   { 
      "id": "AndersenFamily", 
      "grade": 5 
   },

   { 
      "id": "WakefieldFamily", 
      "givenName": "Jesse", 
      "grade": 6 
   } 
] 

```

让我们考虑另一个简单的例子。

![订购条款](img/23cd763da9167b84f4e116c5778b4164.png)

以下是包含 ORDER BY 关键字和 DESC 可选关键字的查询。

```
SELECT f.id, f.parents[0].familyName 
FROM Families f  
ORDER BY f.parents[0].familyName DESC

```

执行上述查询时，将产生以下输出。

```
[ 
   {
      "id": "WakefieldFamily", 
      "familyName": "Wakefield" 
   },

   { 
      "id": "SmithFamily", 
      "familyName": "Smith" 
   },

   {
      "id": "AndersenFamily" 
   }
]

```

# DocumentDB SQL - 迭代

在 DocumentDB SQL 中，微软添加了一个新的构造，可以与 IN 关键字一起使用，以提供对 JSON 数组迭代的支持。FROM 子句中提供了对迭代的支持。

我们将再次考虑前面示例中的类似三个文档。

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

让我们看一个 FROM 子句中没有 IN 关键字的简单示例。

![迭代](img/fe742d67fd7b8e168022aa8a785f72fe.png)

以下查询将从 Families 集合中返回所有父母。

```
SELECT *  
FROM Families.parents

```

执行上述查询时，会产生以下输出。

```
[ 
   [ 
      { 
         "familyName": "Wakefield", 
         "givenName": "Robin" 
      },

      { 
         "familyName": "Miller", 
         "givenName": "Ben" 
      } 
   ], 

   [ 
      { 
         "familyName": "Smith", 
         "givenName": "James" 
      },

      { 
         "familyName": "Curtis", 
         "givenName": "Helen" 
      } 
   ], 

   [ 
      { 
         "firstName": "Thomas", 
         "relationship": "father" 
      },

      {
         "firstName": "Mary Kay", 
         "relationship": "mother" 
      } 
   ] 
] 

```

从上面的输出中可以看出，每个家庭的父母都显示在单独的 JSON 数组中。

让我们看一下同一个示例，但是这次我们将在 FROM 子句中使用 IN 关键字。

![迭代](img/80ea1bea4130f228a59a84ace8b85e89.png)

以下是包含 IN 关键字的查询。

```
SELECT *  
FROM c IN Families.parents

```

执行上述查询时，会产生以下输出。

```
[ 
   { 
      "familyName": "Wakefield", 
      "givenName": "Robin" 
   }, 

   { 
      "familyName": "Miller", 
      "givenName": "Ben" 
   },

   { 
      "familyName": "Smith", 
      "givenName": "James" 
   },

   { 
      "familyName": "Curtis", 
      "givenName": "Helen" 
   },

   { 
      "firstName": "Thomas", 
      "relationship": "father" 
   },

   { 
      "firstName": "Mary Kay", 
      "relationship": "mother" 
   }

   { 
      "id": "WakefieldFamily", 
      "givenName": "Jesse", 
      "grade": 6 
   } 
] 

```

在上面的示例中，可以看到，通过迭代，对集合中的父级执行迭代的查询具有不同的输出数组。因此，每个家庭的所有父母都被添加到一个数组中。

# DocumentDB SQL - 连接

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

# DocumentDB SQL - 别名

在关系数据库中，SQL 别名用于临时重命名表或列标题。类似地，在 DocumentDB 中，别名用于临时重命名 JSON 文档、子文档、对象或任何字段。

重命名是临时更改，实际文档不会更改。基本上，创建别名是为了使字段/文档名称更具可读性。对于别名，使用可选的 AS 关键字。

让我们考虑前面示例中使用的三个类似文档。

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

让我们看一个例子来讨论别名。

![别名](img/2ae9ea1488c408d589ea4e1e4f13700c.png)

以下是将根连接到子文档的查询。我们有别名，例如 f.id AS familyName、c.givenName AS childGivenName 和 c.firstName AS childFirstName。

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

从上面的输出可以看出，文件名发生了变化，但只是暂时的变化，原文件并没有被修改。

# DocumentDB SQL - 数组创建

在DocumentDB SQL中，微软添加了一个关键功能，借助它我们可以轻松创建数组。这意味着当我们运行查询时，它会创建一个类似于 JSON 对象的集合数组作为查询结果。

让我们考虑与前面示例中相同的文档。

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
```