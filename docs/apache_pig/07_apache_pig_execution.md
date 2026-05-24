# Apache Pig - 执行

* * *

在上一章中，我们解释了如何安装 Apache Pig。在本章中，我们将讨论如何执行 Apache Pig。

## Apache Pig 执行模式

Apache Pig 可以以两种模式运行，即**本地模式**和**HDFS 模式**。

### 本地模式

在此模式下，所有文件都从本地主机和本地文件系统安装并运行。不需要 Hadoop 或 HDFS。该模式一般用于测试目的。

### 映射缩减模式

MapReduce 模式是我们使用 Apache Pig 加载或处理 Hadoop 文件系统 (HDFS) 中存在的数据的地方。在这种模式下，每当我们执行 Pig Latin 语句来处理数据时，都会在后端调用 MapReduce 作业，对 HDFS 中存在的数据执行特定操作。

## Apache Pig 执行机制

Apache Pig脚本可以通过三种方式执行，即交互模式、批处理模式和嵌入模式。

*   **交互模式**（Grunt shell）- 您可以使用 Grunt shell 以交互模式运行 Apache Pig。在此 shell 中，您可以输入 Pig Latin 语句并获取输出（使用 Dump 运算符）。

*   **批处理模式（脚本）- 您可以通过在扩展名为****.pig 的**单个文件中编写 Pig Latin 脚本来以批处理模式运行 Apache Pig 。

*   **嵌入式模式**(UDF) - Apache Pig 提供了在 Java 等编程语言中定义我们自己的函数（用户定义函数）的功能，并在我们的脚本**中****使用****它们**。

## 调用 Grunt Shell

**您可以使用-x**选项以所需模式（本地/MapReduce）调用 Grunt shell，如下所示。

| 本地模式 | MapReduce模式 |
| **命令 -**$ ./pig –x 本地 | **命令 -**$ ./pig -x 映射缩减 |
| **输出**-![本地模式输出](img/15558122741aa88cdc9288d39e9e0ab6.png) | **输出**-![MapReduce模式输出](img/72676d722a34a16687cb510fef0b4a22.png) |

这些命令中的任何一个都会为您提供 Grunt shell 提示符，如下所示。

```
grunt>

```

您可以使用“ctrl + d”退出 Grunt shell **。**

调用Grunt shell后，您可以直接在其中输入Pig Latin语句来执行Pig脚本。

```
grunt> customers = LOAD 'customers.txt' USING PigStorage(',');

```

## 以批处理模式执行 Apache Pig

您可以在文件中编写整个 Pig Latin 脚本并使用**–x 命令**执行它。假设我们在名为**Sample_script.pig 的**文件中有一个 Pig 脚本，如下所示。

### 样本脚本.pig

```
student = LOAD 'hdfs://localhost:9000/pig_data/student.txt' USING
   PigStorage(',') as (id:int,name:chararray,city:chararray);

Dump student;

```

现在，您可以执行上述文件中的脚本，如下所示。

| 本地模式 | MapReduce模式 |
| $ pig -x 本地**Sample_script.pig** | $ pig -x mapreduce **Sample_script.pig** |

**注意**- 我们将在后续章节中详细讨论如何在**Bach 模式**和**嵌入模式下运行 Pig 脚本。**