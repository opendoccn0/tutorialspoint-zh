# Neo4j - 删除条款

* * *

REMOVE 子句用于从图形元素（节点或关系）中删除属性和标签。

Neo4j CQL DELETE 和 REMOVE 命令之间的主要区别是 -

*   DELETE操作用于删除节点及其关联关系。
*   REMOVE 操作用于删除标签和属性。

## 删除属性

您可以使用 MATCH 和 REMOVE 子句删除节点的属性。

### 句法

以下是使用 REMOVE 子句删除节点属性的语法。

```
MATCH (node:label{properties . . . . . . . }) 
REMOVE node.property 
RETURN node 

```

### 例子

在继续该示例之前，请创建一个名为**Dhoni**的节点，如下所示。

```
CREATE (Dhoni:player {name: "MahendraSingh Dhoni", YOB: 1981, POB: "Ranchi"})

```

以下是使用 REMOVE 子句删除上面创建的节点的 Cypher 查询示例。

```
MATCH (Dhoni:player {name: "MahendraSingh Dhoni", YOB: 1981, POB: "Ranchi"}) 
REMOVE Dhoni.POB 
RETURN Dhoni 

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![删除兰契](img/c20e122e29c765097a69fc08c6817fd6.png)

### 结果

执行后，您将得到以下结果。在这里，您可以观察到名为 POB 的节点已被删除。

![删除属性结果](img/1163b624f207875f533d2fecf83b228d.png)

## 从节点中删除标签

与属性类似，您还可以使用remove子句从现有节点中删除标签。

### 句法

以下是从节点删除标签的语法。

```
MATCH (node:label {properties . . . . . . . . . . . }) 
REMOVE node:label 
RETURN node 

```

### 例子

以下是使用删除子句从现有节点删除标签的示例 Cypher 查询。

```
MATCH (Dhoni:player {name: "MahendraSingh Dhoni", YOB: 1981, POB: "Ranchi"}) 
REMOVE Dhoni:player 
RETURN Dhoni 

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![删除玩家](img/78e9a25e941a798d32d8564445ff7ae5.png)

### 结果

执行后，您将得到以下结果。在这里，您可以观察到标签已从节点中删除。

![删除结果](img/fac7b7241c46e4387f31a1b4736e33fc.png)

## 删除多个标签

您还可以从现有节点中删除多个标签。

### 句法

以下是从节点中删除多个标签的语法。

```
MATCH (node:label1:label2 {properties . . . . . . . . }) 
REMOVE node:label1:label2 
RETURN node

```

### 例子

在继续该示例之前，请创建一个节点 Ishant，如下所示。

```
CREATE (Ishant:player:person {name: "Ishant Sharma", YOB: 1988, POB: "Delhi"}) 

```

以下是从节点删除多个标签的 Cypher 查询示例。

```
MATCH (Ishant:player:person {name: "Ishant Sharma", YOB: 1988, POB: "Delhi"}) 
REMOVE Ishant:player:person 
RETURN Ishant 

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![删除多标签](img/a2e19b2a58da99898ac0c29a52a53bb7.png)

### 结果

执行后，您将得到以下结果。在这里，您可以观察到指定的标签已从节点中删除。

![多标签结果](img/83158e4fbbc2bb6a25c0ffd5eeffb4f3.png)