# Neo4j CQL - 创建关系

在 Neo4j 中，关系是一个元素，我们使用它连接图的两个节点。这些关系具有数据的方向、类型和形式模式。本章教您如何：

*   建立关系
*   创建现有节点之间的关系
*   创建与标签和属性的关系

## 建立关系

我们可以使用 `CREATE` 子句创建关系。我们将根据连字符“-”和箭头“→”之间关系的方向来指定方括号“[]”内的关系，如以下语法所示。

### 句法

以下是使用 `CREATE` 子句创建关系的语法。

```
CREATE (node1)-[:RelationshipType]->(node2) 
```

### 例子

首先，在数据库中创建两个节点 `Ind` 和 `Dhawan`，如下图。

```
CREATE (Dhawan:player{name: "Shikar Dhawan", YOB: 1985, POB: "Delhi"}) 
CREATE (Ind:Country {name: "India"})
```

现在，在这两个节点之间创建一个名为 `BATSMAN_OF` 的关系：

```
CREATE (Dhawan)-[r:BATSMAN_OF]->(Ind) 
```

最后，返回两个节点以查看创建的关系。

```
RETURN Dhawan, Ind 
```

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

将所需的查询复制并粘贴到美元提示中，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![突出显示的查询](img/bda5ca044f85ca3b203d3bc8936c35c7.png)

### 结果

执行后，您将得到以下结果。

![执行中](img/fd03edeb819404ddbb6a990a11da113a.png)

## 在现有节点之间创建关系

您还可以使用 `MATCH` 子句在现有节点之间创建关系。

### 句法

以下是使用 `MATCH` 子句创建关系的语法。

```
MATCH (a:LabeofNode1), (b:LabeofNode2) 
   WHERE a.name = "nameofnode1" AND b.name = " nameofnode2" 
CREATE (a)-[: Relation]->(b) 
RETURN a,b 
```

### 例子

以下是一个使用 `match` 子句创建关系的 Cypher 查询示例。

```
MATCH (a:player), (b:Country) WHERE a.name = "Shikar Dhawan" AND b.name = "India" 
CREATE (a)-[r: BATSMAN_OF]->(b) 
RETURN a,b 
```

要执行上述查询，请执行以下步骤。

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![现有节点](img/b0f79fadd0926250a66f08814fe4cddc.png)

### 结果

执行后，您将得到以下结果。

![执行中](img/fd03edeb819404ddbb6a990a11da113a.png)

## 创建标签和属性的关系

您可以使用 `CREATE` 子句创建标签和属性的关系。

### 句法

以下是使用 `CREATE` 子句创建标签和属性关系的语法。

```
CREATE (node1)-[label:Rel_Type {key1:value1, key2:value2, . . . n}]-> (node2) 
```

### 例子

以下是一个示例 Cypher 查询，它创建与标签和属性的关系。

```
MATCH (a:player), (b:Country) WHERE a.name = "Shikar Dhawan" AND b.name = "India" 
CREATE (a)-[r:BATSMAN_OF {Matches:5, Avg:90.75}]->(b)  
RETURN a,b 
```

要执行上述查询，请执行以下步骤：

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![标签属性](img/45a562914ffcb96e5fc939f819c046d9.png)

### 结果

执行后，您将得到以下结果。

![执行中](img/fd03edeb819404ddbb6a990a11da113a.png)

## 创建完整路径

在 Neo4j 中，路径是使用连续关系形成的。可以使用 `create` 子句创建路径。

### 句法

以下是使用 `CREATE` 子句在 Neo4j 中创建路径的语法。

```
CREATE p = (Node1 {properties})-[:Relationship_Type]->
   (Node2 {properties})[:Relationship_Type]->(Node3 {properties}) 
RETURN p 
```

### 例子

要执行上述查询，请执行以下步骤：

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![冠军奖杯](img/b88a032964912134b61cc7cad5ecc0ae.png)

### 结果

执行后，您将得到以下结果。

![结果](img/43f4106f801c2dc9eebae5253d510ae5.png)