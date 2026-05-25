# Neo4j - 丢弃独特的

* * *

我们已经在前一章中通过示例讨论了创建 UNIQUE 约束操作。在本章中，我们将通过示例讨论删除 UNIQUE 约束操作。

Neo4j CQL 提供“DROP CONSTRAINT”命令来从节点或关系属性中删除现有的唯一约束。

## 句法

以下是在 Neo4j 中删除 UNIQUE 约束的语法。

```
DROP CONSTRAINT ON (node:label) 
ASSERT node.id IS UNIQUE 

```

## 例子

**以下是一个示例 Cypher 查询，用于删除属性id**上的 UNIQUE 约束。

```
DROP CONSTRAINT ON (n:player) 
ASSERT n.id IS UNIQUE 

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![掉落约束](img/99e584cdb6b1b0ae8cec56e2aa0139c7.png)

## 结果

执行后，您将得到以下结果。

![移除约束](img/afa4343ff8e544974b26bdaa34c9ece7.png)