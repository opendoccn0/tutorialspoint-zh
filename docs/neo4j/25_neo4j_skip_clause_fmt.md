# Neo4j - 跳过子句

## SKIP 子句

`SKIP` 子句用于定义从哪一行开始，包括输出中的行。

### 例子

在继续该示例之前，请创建 5 个节点，如下所示。

```cypher
CREATE(Dhawan:player{name:"shikar Dhawan", YOB: 1985, runs:363, country: "India"})
CREATE(Jonathan:player{name:"Jonathan Trott", YOB:1981, runs:229, country:"South Africa"})
CREATE(Sangakkara:player{name:"Kumar Sangakkara", YOB:1977, runs:222, country:"Srilanka"})
CREATE(Rohit:player{name:"Rohit Sharma", YOB: 1987, runs:177, country:"India"})
CREATE(Virat:player{name:"Virat Kohli", YOB: 1988, runs:176, country:"India"})
```

以下是一个示例 `Cypher` 查询，它返回数据库中的所有节点，跳过前 3 个节点。

```cypher
MATCH (n)  
RETURN n.name, n.runs 
ORDER BY n.runs DESC 
SKIP 3 
```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 `Neo4j` 桌面应用程序并启动 `Neo4j` 服务器。使用 `URL http://localhost:7474/` 打开 `Neo4j` 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![跳过](img/9713333df5772a832feeeb992dd8ba0d.png)

### 结果

执行后，您将得到以下结果。

![跳过结果](img/6a8cd69d07de6eb7c91ee33e32aff320.png)

## 跳过使用表达式

您可以使用表达式跳过结果记录。

### 例子

以下是一个使用 `SKIP` 子句和表达式的 `Cypher` 查询示例。

```cypher
MATCH (n)  
RETURN n.name, n.runs 
ORDER BY n.runs DESC 
SKIP toInt (2*rand())+ 1 
```

**步骤 1** - 打开 `Neo4j` 桌面应用程序并启动 `Neo4j` 服务器。使用 `URL http://localhost:7474/` 打开 `Neo4j` 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![跳过表达式](img/9d6e8e54ccb5d839f7fb21295f0103f9.png)

### 结果

执行后，您将得到以下结果。

![跳过表达式结果](img/2de1d61f1b614a7541fc7f3275ae9f5a.png)