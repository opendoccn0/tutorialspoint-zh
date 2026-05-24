# Apache Pig - 描述运算符

* * *

**描述**运算符用于查看关系的模式。

## 句法

**描述**运算符的语法如下 -

```
grunt> Describe Relation_name

```

## 例子

假设我们在HDFS中有一个文件**student_data.txt**，其内容如下。

```
001,Rajiv,Reddy,9848022337,Hyderabad
002,siddarth,Battacharya,9848022338,Kolkata
003,Rajesh,Khanna,9848022339,Delhi
004,Preethi,Agarwal,9848022330,Pune
005,Trupthi,Mohanthy,9848022336,Bhuwaneshwar
006,Archana,Mishra,9848022335,Chennai.

```

我们已经使用 LOAD 运算符将其读入关系**学生**中，如下所示。

```
grunt> student = LOAD 'hdfs://localhost:9000/pig_data/student_data.txt' USING PigStorage(',')
   as ( id:int, firstname:chararray, lastname:chararray, phone:chararray, city:chararray );

```

**现在，让我们描述名为Student**的关系并验证架构，如下所示。

```
grunt> describe student;

```

## 输出

执行上述**Pig Latin**语句后，它将产生以下输出。

```
grunt> student: { id: int,firstname: chararray,lastname: chararray,phone: chararray,city: chararray }

```