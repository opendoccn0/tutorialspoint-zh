# Neo4j - 删除条款

***

您可以使用 `DELETE` 子句从数据库中删除节点和关系。

## 删除所有节点和关系

以下是使用 `DELETE` 子句删除数据库中所有节点和关系的查询。

### 询问

```
MATCH (n) DETACH DELETE n
```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![分离匹配](img/3bd4ad141b440e673132246b32df8bcf.png)

这将从 Neo4j 数据库中删除所有节点和关系并将其清空。

## 删除特定节点

要删除特定节点，您需要在上述查询中的“n”位置指定该节点的详细信息。

### 句法

以下是使用 `DELETE` 子句从 Neo4j 删除特定节点的语法。

```
MATCH (node:label {properties . . . . . . . . . .  }) 
DETACH DELETE node
```

### 例子

在继续该示例之前，请在 Neo4j 数据库中创建一个节点“Ishant”，如下所示。

```
CREATE (Ishant:player {name: "Ishant Sharma", YOB: 1988, POB: "Delhi"}) 
```

以下是一个示例 Cypher 查询，它使用 `DELETE` 子句删除上面创建的节点。

```
MATCH (Ishant:player {name: "Ishant Sharma", YOB: 1988, POB: "Delhi"}) 
DETACH DELETE Ishant
```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![特定节点](img/604fa101e8fe22297f41796ac3840db6.png)

### 结果

执行后，您将得到以下结果。这里可以观察到指定的节点被删除了。

![已删除的节点](img/fb0195d48fc6c7b7025c33b1cbdeede0.png)