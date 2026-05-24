# Impala - 描述语句

* * *

**Impala中的describe**语句用于给出表的描述。该语句的结果包含有关表的信息，例如列名及其数据类型。

## 句法

**以下是 Impala描述**语句的语法。

```
Describe table_name;

```

## 例子

例如，假设我们在 Impala 中有一个名为**customer**的表，其中包含以下数据 -

```
ID    NAME     AGE    ADDRESS     SALARY
--- --------- ----- ----------- -----------
1   Ramesh     32    Ahmedabad    20000
2   Khilan     25    Delhi        15000
3   Hardik     27    Bhopal       40000
4   Chaitali   25    Mumbai       35000
5   kaushik    23    Kota         30000
6   Komal      22    Mp           32000

```

您可以使用**描述语句获取****客户**表的描述，如下所示 -

 **```
[quickstart.cloudera:21000] > describe customer;

```

执行上述查询时，Impala 会获取指定表的**元数据**并显示出来，如下所示。

```
Query: describe customer

+---------+--------+---------+ 
| name    | type   | comment | 
+---------+--------+---------+ 
| id      | int    |         |                    
| name    | string |         | 
| age     | int    |         | 
| address | string |         | 
| salary  | bigint |         |
+---------+--------+---------+ 

Fetched 5 row(s) in 0.51s

```

## 使用色调描述记录

打开 Impala 查询编辑器并在其中输入**描述**语句，然后单击执行按钮，如以下屏幕截图所示。

![描述记录](img/f7864e6048c26ed3d1ca5d5be189ef75.png)

执行查询后，如果向下滚动并选择**“结果”**选项卡，您可以看到表的元数据，如下所示。

![结果选项卡](img/0b022707c365469c65ca8ae94b39132f.png)**