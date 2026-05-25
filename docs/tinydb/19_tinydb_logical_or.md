# TinyDB - 逻辑或

* * *

“逻辑或”运算符组合多个条件，并且仅当满足其中一个条件时才计算结果为 True。TinyDB 逻辑 OR 对数据库的两个查询进行操作。如果任何一个查询为 True，TinyDB 将获取所需的数据。另一方面，如果两个查询都为 False，则返回空白。

## 句法

**TinyDB逻辑或**的语法如下 -

```
db.search((Query().(query1) | (Query().(query2) 

```

这里，**字段**代表我们想要访问的数据部分。**Query()是我们名为****Student 的**JSON 表创建的对象。如果满足任何一个条件，它将获取数据，否则将返回空白。

让我们举几个例子，看看它是如何工作的。我们将使用前面所有章节中使用的相同**学生数据库。**

## 实施例1

让我们看看当我们对“st_name”和“subject”字段应用逻辑或并检查以下条件时，TinyDB Student 数据库会返回什么：“st_name=lakhan”和“subject=TinyDB” -

```
from tinydb import TinyDB, Query
db = TinyDB('student.json')
db.search ((Query().st_name == 'lakan') | (Query().subject == 'TinyDB')) 

```

此查询将获取以下行 -

```
[
   {
      "roll_number":1,
      "st_name":"elen",
      "mark":250,
      "subject":"TinyDB",
      "address":"delhi"
   },
   {
      "roll_number":4,
      "st_name":"lakhan",
      "mark":200,
      "subject":"MySQL",
      "address":"mumbai"
   },
   {
      "roll_number":5,
      "st_name":"karan",
      "mark":275,
      "subject":"TinyDB",
      "address":"benglore"
   }
]

```

## 实施例2

在此示例中，让我们对“subject”和“roll_number”字段应用逻辑或 -

```
from tinydb import TinyDB, Query
db = TinyDB('student.json')
db.search((student.subject.search('M')) | (student.roll_number < 5))

```

此查询将获取“主题”字段以字母“M”开头或“roll_number”小于“5”的所有行。

```
[
   {
      "roll_number":1,
      "st_name":"elen",
      "mark":250,
      "subject":"TinyDB",
      "address":"delhi"
   },
   {
      "roll_number":2,
      "st_name":"Ram",
      "mark":[
         250,
         280
      ],
      "subject":[
         "TinyDB",
         "MySQL"
      ],
      "address":"delhi"
   },
   {
      "roll_number":3,
      "st_name":"kevin",
      "mark":[
         180,
         200
      ],
      "subject":[
         "oracle",
         "sql"
      ],
      "address":"keral"
   },
   {
      "roll_number":4,
      "st_name":"lakhan",
      "mark":200,
      "subject":"MySQL",
      "address":"mumbai"
   }
]

```