# Neo4j - 创建唯一约束

* * *

在 Neo4j 数据库中，CQL CREATE 命令始终创建一个新节点或关系，这意味着即使您使用相同的值，它也会插入一个新行。根据我们对某些节点或关系的应用程序要求，我们必须避免这种重复。为此，我们应该使用一些数据库约束来针对节点或关系的一个或多个属性创建规则。

与 SQL 一样，Neo4j 数据库也支持对节点或关系属性的 UNIQUE 约束。UNIQUE 约束用于避免重复记录并强制执行数据完整性规则。

## 创建唯一约束

Neo4j CQL 提供“CREATE CONSTRAINT”命令来创建对节点或关系属性的唯一约束。

### 句法

以下是在 Neo4j 中创建 UNIQUE 约束的语法。

```
MATCH (root {name: "Dhawan"}) 
CREATE UNIQUE (root)-[:LOVES]-(someone) 
RETURN someone 

```

### 例子

在继续该示例之前，请创建 4 个节点，如下所示。

```
CREATE(Dhawan:player{id:001, name: "shikar Dhawan", YOB: 1995, POB: "Delhi"}) 
CREATE(Jonathan:player {id:002, name: "Jonathan Trott", YOB: 1981, POB: "CapeTown"}) 
CREATE(Sangakkara:player {id:003, name: "Kumar Sangakkara", YOB: 1977, POB: "Matale"}) 
CREATE(Rohit:player {id:004, name: "Rohit Sharma", YOB: 1987, POB: "Nagpur"}) 
CREATE(Virat:player {id:005, name: "Virat Kohli", YOB: 1988, POB: "Delhi"}) 

```

以下是使用 Neo4j 在属性 id 上创建 UNIQUE 约束的示例 Cypher 查询。

```
CREATE CONSTRAINT ON (n:player) ASSERT n.id IS UNIQUE

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![创造独特](img/2401264accfb42a4e6b4474c87b967d1.png)

### 结果

执行后，您将得到以下结果。

![添加约束](img/e448fd6e804d98e879b3b2d5113be63f.png)

### 确认

现在，尝试添加另一个具有冗余 id 值的节点。在这里，我们尝试创建一个 id 为**002 的**节点。

```
CREATE (Jadeja:player {id:002, name: "Ravindra Jadeja", YOB: 1988, POB: "NavagamGhed"}) 

```

如果执行此查询，您将收到一条错误消息，如以下屏幕截图所示。

![节点标签播放](img/8699a50952bd25dac4a6108eec00c4b7.png)