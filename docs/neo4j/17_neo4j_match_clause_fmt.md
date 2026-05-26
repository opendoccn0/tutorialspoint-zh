# Neo4j - 匹配子句

在本章中，我们将了解 `MATCH` 子句以及使用该子句可以执行的所有功能。

## 使用 Match 获取所有节点

使用 Neo4j 的 `MATCH` 子句，您可以检索 Neo4j 数据库中的所有节点。

### 例子

在继续该示例之前，请创建 3 个节点和 2 个关系，如下所示。

```cypher
CREATE (Dhoni:player {name: "MahendraSingh Dhoni", YOB: 1981, POB: "Ranchi"}) 
CREATE (Ind:Country {name: "India", result: "Winners"}) 
CREATE (CT2013:Tornament {name: "ICC Champions Trophy 2013"}) 
CREATE (Ind)-[r1:WINNERS_OF {NRR:0.938 ,pts:6}]->(CT2013) 

CREATE(Dhoni)-[r2:CAPTAIN_OF]->(Ind)  
CREATE (Dhawan:player{name: "shikar Dhawan", YOB: 1995, POB: "Delhi"}) 
CREATE (Jadeja:player {name: "Ravindra Jadeja", YOB: 1988, POB: "NavagamGhed"})  

CREATE (Dhawan)-[:TOP_SCORER_OF {Runs:363}]->(Ind) 
CREATE (Jadeja)-[:HIGHEST_WICKET_TAKER_OF {Wickets:12}]->(Ind) 
```

以下查询返回 Neo4j 数据库中的所有节点。

```cypher
MATCH (n) RETURN n 
```

要执行上述查询，请执行以下步骤 -

`步骤 1` - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

`步骤 2` - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![比赛返回](img/0d1b0f6b1b53bacf95b2cd8e34e3fa7b.png)

### 结果

执行后，您将得到以下结果。

![执行结果](img/c859cb45d58c3af9fc4558a69a3fcd32.png)

## 获取特定标签下的所有节点

使用 `MATCH` 子句，您可以获取特定标签下的所有节点。

### 句法

以下是获取特定标签下的所有节点的语法。

```cypher
MATCH (node:label) 
RETURN node 
```

### 例子

以下是一个 Cypher 查询示例，它返回数据库中标签 `player` 下的所有节点。

```cypher
MATCH (n:player) 
RETURN n 
```

要执行上述查询，请执行以下步骤 -

`步骤 1` - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

`步骤 2` - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![N 玩家](img/8df564d8f00ab5a3825abe57b7403124.png)

### 结果

执行后，您将得到以下结果。

![特定标签](img/adbdc982784c13e7e5b93c54d9b66a4f.png)

## 按关系匹配

您可以使用 `MATCH` 子句基于关系检索节点。

### 句法

以下是使用 `MATCH` 子句基于关系检索节点的语法。

```cypher
MATCH (node:label)<-[: Relationship]-(n) 
RETURN n 
```

### 例子

以下是使用 `MATCH` 子句基于关系检索节点的 Cypher 查询示例。

```cypher
MATCH (Ind:Country {name: "India", result: "Winners"})<-[: TOP_SCORER_OF]-(n) 
RETURN n.name 
```

要执行上述查询，请执行以下步骤 -

`步骤 1` - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

`步骤 2` - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![最佳射手](img/e3ff22549230514dff9b6a013d7e0009.png)

### 结果

执行后，您将得到以下结果。

![匹配关系](img/04548ffa8323088103ea006ecc43da31.png)

## 删除所有节点

您可以使用 `MATCH` 子句删除所有节点。

### 询问

以下是删除 Neo4j 中所有节点的查询。

```cypher
MATCH (n) detach delete n 
```

要执行上述查询，请执行以下步骤 -

`步骤 1` - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

`步骤 2` - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![所需压力](img/ef597c4c28c5f3cf12fcacdf771e733f.png)

### 结果

执行后，您将得到以下结果。

![已删除的关系](img/cbc731f2a2c56873727fe677d68d79e6.png)