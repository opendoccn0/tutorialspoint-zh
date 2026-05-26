# Neo4j - 索引

Neo4j SQL 支持节点或关系属性上的索引，以提高应用程序的性能。我们可以为具有相同标签名称的所有节点的属性创建索引。
我们可以在 `MATCH` 或 `WHERE` 或 `IN` 运算符上使用这些索引列来改进 CQL 命令的执行。
在本章中，我们将讨论如何 -
*   创建索引
*   删除索引

## 创建索引

Neo4j CQL 提供 `CREATE INDEX` 命令来在节点或关系属性上创建索引。

### 句法

以下是在 Neo4j 中创建索引的语法。

```cypher
CREATE INDEX ON:label (node)
```

### 例子

在继续该示例之前，请创建一个节点 `Dhawan`，如下所示。

```cypher
CREATE (Dhawan:player{name: "shikar Dhawan", YOB: 1995, POB: "Delhi"})
```

以下是一个示例 Cypher 查询，用于在 Neo4j 中的节点 `Dhawan` 上创建索引。

```cypher
CREATE INDEX ON:player(Dhawan)
```

要执行上述查询，请执行以下步骤 -
**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下所示。
![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)
**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。
![索引开启](img/be730c333d0871600c86025d2ac01cdd.png)

### 结果

执行后，您将得到以下结果。
![添加索引](img/9c8e93aa66c2faebeec066b0e3b9e58a.png)

## 删除索引

Neo4j CQL 提供 `DROP INDEX` 命令来删除节点或关系属性的现有索引。

### 句法

以下是在 Neo4j 中创建索引的语法。

```cypher
DROP INDEX ON:label(node)
```

### 例子

以下是一个示例 Cypher 查询，用于在 Neo4j 中名为 `Dhawan` 的节点上创建索引。

```cypher
DROP INDEX ON:player(Dhawan)
```

要执行上述查询，请执行以下步骤 -
**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。使用 URL `http://localhost:7474/` 打开 Neo4j 的内置浏览器应用程序，如下图所示。
![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)
**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。
![下降指数](img/5d98b15ed9fa6029775919289e92097f.png)

### 结果

执行后，您将得到以下结果。
![删除索引](img/ad97d183a6ca89efb4411ed95c37c326.png)