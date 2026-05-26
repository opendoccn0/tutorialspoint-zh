# MS Access - SQL 视图

在本章中，我们将介绍 SQL 视图。每当您在查询设计中创建查询时，Access 都会自动为您创建 SQL 查询。这实际上是从表中检索数据。要查看在查询设计中创建查询时如何在 sql 中创建查询，让我们打开您的数据库。

从`创建`选项卡中选择`查询设计`并添加`tblEmployees`表。

![SQL视图](img/e290b3771f191c63fedfa8446679efcd.png)

![员工设计](img/b34c5b5f134dfbc1dfbb3ec965fe66e9.png)

选择您想要作为查询结果查看的字段，然后运行查询。

![字段查询结果](img/fe78e206f0c9bbeb15b52b93b195aa81.png)

现在您可以看到所有员工信息作为查询结果。您已在查询网格中选择了某些字段；同时，MS Access 还使用从查询网格获得的结果创建了 SQL 查询。

要查看 SQL，请转到“主页”选项卡。从“视图”菜单中选择`SQL视图`，您将看到查询的 SQL。

![主页选项卡](img/c4fcf351bd8603714fb4a2ad68de700e.png)

## 例子

下面是另一个例子，我们将看到正在进行的项目。

![项目进展](img/4d2447eba140db2b385b2e3353eabc8b.png)

![导航关系](img/9447dd31091e72a5be8294bffa8c1635.png)

现在让我们运行您的查询。

![任务标题](img/742d659aa71ee28b7174e6cda027013d.png)

要查看 SQL，请从“视图”菜单中选择“SQL 视图”。

![SQL查询](img/4c0128a7a76d84d7b67992035aed592a.png)

您可以看到 Access 自动生成的 SQL 查询。这有助于从两个表中检索数据。

```
SELECT tblEmployees.FirstName, tblEmployees.LastName, tblProjects.ProjectName
FROM tblEmployees INNER JOIN tblProjects ON tblEmployees.EmployeeID = tblProjects.EmployeeID;
```