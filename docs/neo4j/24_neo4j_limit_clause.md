# Neo4j - 限制条款

* * *

**limit**子句用于限制输出中的行数。

### 句法

以下是 LIMIT 子句的语法。

```
MATCH (n) 
RETURN n 
ORDER BY n.name 
LIMIT 3 

```

### 例子

在继续该示例之前，请在 Neo4j 数据库中创建 5 个节点，如下所示。

```
CREATE(Dhawan:player{name:"shikar Dhawan", YOB: 1985, runs:363, country: "India"})
CREATE(Jonathan:player{name:"Jonathan Trott", YOB:1981, runs:229, country:"South Africa"})
CREATE(Sangakkara:player{name:"Kumar Sangakkara", YOB:1977, runs:222, country:"Srilanka"})
CREATE(Rohit:player{name:"Rohit Sharma", YOB: 1987, runs:177, country:"India"})
CREATE(Virat:player{name:"Virat Kohli", YOB: 1988, runs:176, country:"India"})

```

以下是一个示例 Cypher 查询，它按降序返回上面创建的节点，并将结果中的记录限制为 3。

```
MATCH (n)  
RETURN n.name, n.runs 
ORDER BY n.runs DESC 
LIMIT 3 

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![限制](img/b0b4860f22a08e411a55af5ad4327924.png)

### 结果

执行后，您将得到以下结果。

![极限结果](img/09483e97252ae6d36f79b2a9b36edfc2.png)

## 用表达式限制

您还可以将 LIMIT 子句与表达式一起使用。

### 例子

以下是一个示例 Cypher 查询，它使用表达式限制记录。

```
MATCH (n) 
RETURN n.name, n.runs 
ORDER BY n.runs DESC 
LIMIT toInt(3 * rand())+ 1 

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![表达限制](img/d70781bc9216c6d20b364a88da45bd14.png)

### 结果

执行后，您将得到以下结果。

![表达结果](img/c54bda84e38a4d4b88669101ce5c6d22.png)