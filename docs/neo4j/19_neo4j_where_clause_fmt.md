# Neo4j - Where 子句

与 SQL 一样，Neo4j CQL 在 CQL `MATCH` 命令中提供了 `WHERE` 子句来过滤 `MATCH` 查询的结果。

### 句法

以下是 `WHERE` 子句的语法。

```
MATCH (label)  
WHERE label.country = "property" 
RETURN label 
```

### 例子

在继续该示例之前，请在数据库中创建五个节点，如下所示。

```
CREATE(Dhawan:player{name:"shikar Dhawan", YOB: 1985, runs:363, country: "India"})
CREATE(Jonathan:player{name:"Jonathan Trott", YOB:1981, runs:229, country:"South Africa"})
CREATE(Sangakkara:player{name:"Kumar Sangakkara", YOB:1977, runs:222, country:"Srilanka"})
CREATE(Rohit:player{name:"Rohit Sharma", YOB: 1987, runs:177, country:"India"})
CREATE(Virat:player{name:"Virat Kohli", YOB: 1988, runs:176, country:"India"})
CREATE(Ind:Country {name: "India", result: "Winners"})
```

以下是一个示例 Cypher 查询，它使用 `WHERE` 子句返回属于印度国家的所有玩家（节点）。

```
MATCH (player)  
WHERE player.country = "India" 
RETURN player 
```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![玩家所在位置](img/a08bb5fbe3e7f02267b43d01898fced1.png)

### 结果

执行后，您将得到以下结果。

![结果在哪里](img/2549edd146c3f101f61dd17cc11d6a27.png)

## 具有多个条件的 WHERE 子句

您还可以使用 `WHERE` 子句来验证多个条件。

### 句法

以下是在 Neo4j 中使用具有多个条件的 `WHERE` 子句的语法。

```
MATCH (emp:Employee)  
WHERE emp.name = 'Abc' AND emp.name = 'Xyz' 
RETURN emp 
```

### 例子

以下是一个示例 Cypher 查询，它使用两个条件过滤 Neo4j 数据库中的节点。

```
MATCH (player)  
WHERE player.country = "India" AND player.runs >=175 
RETURN player 
```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![返回玩家](img/4906a7a85894700d1ead048669712704.png)

### 结果

执行后，您将得到以下结果。

![条件结果](img/5988c8314fdab396678651e6b17b6b29.png)

## 使用与 Where 子句的关系

您还可以使用 `Where` 子句使用关系来过滤节点。

### 例子

假设我们的数据库中有以下图表。

![假设数据库](img/9cf812ded534b97a1551440b38ad6b17.png)

以下是使用 `WHERE` 子句检索印度得分最高的 Cypher 查询示例，如下所示。

```
MATCH (n) 
WHERE (n)-[: TOP_SCORER_OF]->( {name: "India", result: "Winners"}) 
RETURN n 
```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![获奖者结果](img/f1a0bc720a2f02b821d7112ffaf9e3dc.png)

### 结果

执行后，您将得到以下结果。在这里，您可以观察到 Neo4j 返回了节点，该节点与节点名为 India 的国家/地区具有 `TOP_SCORER_OF` 关系。

![返回节点](img/63ade04fcc5a863545c95a7fb25c4deb.png)