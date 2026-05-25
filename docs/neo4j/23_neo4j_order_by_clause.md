# Neo4j - 按条款排序

* * *

您可以使用 ORDER BY 子句按顺序排列结果数据。

### 句法

以下是 ORDER BY 子句的语法。

```
MATCH (n)  
RETURN n.property1, n.property2 . . . . . . . .  
ORDER BY n.property

```

### 例子

在继续该示例之前，请在 Neo4j 数据库中创建 5 个节点，如下所示。

```
CREATE(Dhawan:player{name:"shikar Dhawan", YOB: 1985, runs:363, country: "India"})
CREATE(Jonathan:player{name:"Jonathan Trott", YOB:1981, runs:229, country:"South Africa"})
CREATE(Sangakkara:player{name:"Kumar Sangakkara", YOB:1977, runs:222, country:"Srilanka"})
CREATE(Rohit:player{name:"Rohit Sharma", YOB: 1987, runs:177, country:"India"})
CREATE(Virat:player{name:"Virat Kohli", YOB: 1988, runs:176, country:"India"})

```

以下是一个示例 Cypher 查询，它按照玩家使用 ORDERBY 子句得分的顺序返回上面创建的节点。

```
MATCH (n)  
RETURN n.name, n.runs 
ORDER BY n.runs 

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![返回名称](img/9ae29245c7a114e9ca75cb1b065b19e0.png)

### 结果

执行后，您将得到以下结果。

![记录](img/9bcce4ae82c1c0f8132b041a9f2b69cf.png)

## 按多个属性对节点排序

**您可以使用ORDEYBY**子句根据多个属性排列节点。

### 句法

以下是使用 ORDERBY 子句按多个属性排列节点的语法。

```
MATCH (n) 
RETURN n 
ORDER BY n.age, n.name 

```

### 例子

以下是一个 Cypher 查询示例，它根据属性（运行和国家/地区）排列本章前面创建的节点。

```
MATCH (n) 
RETURN n.name, n.runs, n.country 
ORDER BY n.runs, n.country

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![按运行顺序](img/95360b51628873d028c761b8511a5c67.png)

### 结果

执行后，您将得到以下结果。

![排序节点](img/19d24bae726f27212f3593134dd47700.png)

## 按降序对节点进行排序

**您可以使用ORDERBY**子句按降序排列数据库中的节点。

### 句法

以下是在数据库中排列节点的语法。

```
MATCH (n) 
RETURN n 
ORDER BY n.name DESC 

```

### 例子

以下是一个示例 Cypher 查询，它使用 ORDERBY 子句按降序排列数据库中的节点。

```
MATCH (n)  
RETURN n.name, n.runs 
ORDER BY n.runs DESC 

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![降序](img/8d17cafc1a91bb5dd2eab83286c5097b.png)

### 结果

执行后，您将得到以下结果。

![订购方式](img/48299f3b7a73a909efd70bf767a71d92.png)