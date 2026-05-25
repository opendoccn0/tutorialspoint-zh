# Neo4j - With 子句

* * *

您可以使用WITH 子句将查询艺术链接在一起。

## 句法

以下是WITH 子句的语法。

```
MATCH (n) 
WITH n 
ORDER BY n.property 
RETURN collect(n.property) 

```

## 例子

以下是一个示例 Cypher 查询，演示了WITH 子句的用法。

```
MATCH (n) 
WITH n 
ORDER BY n.name DESC LIMIT 3 
RETURN collect(n.name) 

```

要执行上述查询，请执行以下步骤 -

**步骤 1** - 打开 Neo4j 桌面应用程序并启动 Neo4j 服务器。**使用 URL http://localhost:7474/**打开 Neo4j 的内置浏览器应用程序，如下图所示。

![浏览器应用程序](img/66ce74bf1bc37cc63e370d182484e787.png)

**步骤 2** - 在美元提示中复制并粘贴所需的查询，然后按以下屏幕截图中突出显示的播放按钮（以执行查询）。

![返回 收集](img/3c52cc982b5274f8254ada1731718e05.png)

## 结果

执行后，您将得到以下结果。

![收集结果](img/8bf14a5ffb3b6cd355b50ef89151698d.png)