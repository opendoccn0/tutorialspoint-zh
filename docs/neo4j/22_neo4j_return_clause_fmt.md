# Neo4j - 退货条款

RETURN 子句用于在 Neo4j 中返回节点、关系和属性。在本章中，我们将学习如何 -
*   返回节点
*   返回多个节点
*   返回关系
*   返回属性
*   返回所有元素
*   返回带有列别名的变量

## 返回节点

您可以使用 `RETURN` 子句返回节点。

### 句法

以下是使用 `RETURN` 子句返回节点的语法。

```
Create (node:label {properties}) 
RETURN node 
```

### 例子

在继续该示例之前，请创建 3 个节点和 2 个关系，如下所示。

```
Create (Dhoni:player {name: "MahendraSingh Dhoni", YOB: 1981, POB: "Ranchi"}) 
CREATE (Ind:Country {name: "India", result: "Winners"}) 
CREATE (CT2013:Tornament {name: "ICC Champions Trophy 2013"}) 
CREATE (Ind)-[r1:WINNERS_OF {NRR:0.938 ,pts:6}]->(CT2013) 
CREATE(Dhoni)-[r2:CAPTAIN_OF]->(Ind) 
```

以下是一个示例 Cypher 查询，它创建一个名为 `Dhoni` 的节点并返回它。

```
Create (Dhoni:player {name: "MahendraSingh Dhoni", YOB: 1981, POB: "Ranchi"}) 
RETURN Dhoni
```

要执行上述查询，请执行以下步骤 -
**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![返回](img/97e5bd545b3f0290a12a1ef69eb7cc9c.png)

### 结果

执行后，您将得到以下结果。

![创建玩家](img/686efef60a3085b207c49097191b3472.png)

## 返回多个节点

您还可以使用 `return` 子句返回多个节点。

### 句法

以下是使用 `return` 子句返回多个节点的语法。

```
CREATE (Ind:Country {name: "India", result: "Winners"}) 
CREATE (CT2013:Tornament {name: "ICC Champions Trophy 2013"}) 
RETURN Ind, CT2013 
```

### 例子

以下是使用 `return` 子句返回多个节点的 Cypher 查询示例。

```
CREATE (Ind:Country {name: "India", result: "Winners"}) 
CREATE (CT2013:Tornament {name: "ICC Champions Trophy 2013"}) 
RETURN Ind, CT2013 
```

要执行上述查询，请执行以下步骤 -
**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![多节点](img/640e482bf0135642dec844b54a3b9066.png)

### 结果

执行后，您将得到以下结果。在这里您可以观察到 Neo4j 返回了 2 个节点。

![创建比赛](img/ac57539b2043282e8d2a0a613e8cfbb1.png)

## 回归关系

您还可以使用 `Return` 子句返回关系。

### 句法

以下是使用 `RETURN` 子句返回关系的语法。

```
CREATE (node1)-[Relationship:Relationship_type]->(node2) 
RETURN Relationship 
```

### 例子

以下是一个示例 Cypher 查询，它创建两个关系并返回它们。

```
CREATE (Ind)-[r1:WINNERS_OF {NRR:0.938 ,pts:6}]->(CT2013) 
CREATE(Dhoni)-[r2:CAPTAIN_OF]->(Ind) 
RETURN r1, r2 
```

要执行上述查询，请执行以下步骤 -
**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![关系回报](img/7ed9c5476543e5e6520fdc0c52f339aa.png)

### 结果

执行后，您将得到以下结果。

![创造赢家](img/4719bda82781bfe2081d1165d17abc61.png)

## 返回属性

您还可以使用 `RETURN` 子句返回属性。

### 句法

以下是使用 `RETURN` 子句返回属性的语法。

```
Match (node:label {properties . . . . . . . . . . }) 
Return node.property 
```

### 例子

以下是返回节点属性的密码查询示例。

```
Match (Dhoni:player {name: "MahendraSingh Dhoni", YOB: 1981, POB: "Ranchi"}) 
Return Dhoni.name, Dhoni.POB 
```

要执行上述查询，请执行以下步骤 -
**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![物业回报](img/b02f7bff46b602a507e99a19d2514ae9.png)

### 结果

执行后，您将得到以下结果。

![流媒体](img/dbac8f8ea975d307c33ad965c3f4d8ec.png)

## 返回所有元素

您可以使用 `RETURN` 子句返回 Neo4j 数据库中的所有元素。

### 例子

以下是返回数据库中所有元素的 Cypher 查询示例。

```
Match p = (n {name: "India", result: "Winners"})-[r]-(x)  
RETURN * 
```

要执行上述查询，请执行以下步骤 -
**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![所有元素](img/34dc97df5c55fbe0be4c9ea1d9e6e7bc.png)

### 结果

执行后，您将得到以下结果。

![所有元素结果](img/3c3e94363bd1c745ad90cc6ed46abfc2.png)

## 返回带有列别名的变量

您可以使用 Neo4j 中的 `RETURN` 子句返回带有别名的特定列。

### 例子

以下是一个示例 Cypher 查询，它将 `POB` 列返回为 `Place Of Birth`。

```
Match (Dhoni:player {name: "MahendraSingh Dhoni", YOB: 1981, POB: "Ranchi"}) 
Return Dhoni.POB as Place Of Birth
```

要执行上述查询，请执行以下步骤 -
**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![返回栏](img/abaf7011617f86d0b9548e9bd5a06552.png)

### 结果

执行后，您将得到以下结果。

![列别名](img/28f9eec89e4605019d8bcdc8ceca9873.png)