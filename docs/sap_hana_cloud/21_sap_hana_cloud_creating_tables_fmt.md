# SAP HANA Cloud - 创建表

您可以在 SAP HANA Cloud 平台中创建表并从各种来源加载数据。可以使用数据库资源管理器中的 `SQL 控制台`选项执行数据加载。通常可以创建两种类型的数据库表。

*   `物理或逻辑表`- 您可以像普通数据库表一样加载和查询数据
*   `虚拟表`- 这些表通常指向远程源

可以在设计时使用 `SAP Web IDE` 创建表，并使用 `HANA 部署基础设施`进行部署。

要创建表，请导航到 `HANA 数据库资源管理器`并打开 `SAP HANA 数据库`实例。`SAP HANA 数据库资源管理器`可以从 `SAP HANA Cloud`实例的“操作”菜单打开 → 执行 `SQL`并浏览对象。

这将在新选项卡中打开 `SAP HANA 数据库资源管理器`。首次访问时，请提供数据库用户名和密码。

![平台驾驶舱](img/55637b320f3d96516f57a36528e9de13.png)

在 `HANA 数据库资源管理器`中，您可以查看 `HANA 云平台`中可用的数据库。每个实例都有自己的目录 → 导航到 `HANA DB`的目录选项卡，您可以与数据库中的数据交互或创建新的表/模式或数据库视图。

右键单击数据库实例 → 打开 `SQL 控制台`，从 `HANA 数据库资源管理器`打开 `SQL 控制台`。可以执行以下功能 -

要创建模式，您可以使用 `CREATE SCHEMA`语句 -

```sql
CREATE SCHEMA TEST1;
```

要创建表，您可以使用 `CREATE TABLE`语句 -

```sql
CREATE COLUMN TABLE TEST1.Test (
   Pincode CHAR(5) PRIMARY KEY, City CHAR (30)
   NOT NULL, Country CHAR(10) NOT NULL);
```

要将数据插入表中，您可以使用 `INSERT`语句 -

```sql
INSERT INTO Test1.Test VALUES ('12203','Hongkong','JAPAN');
INSERT INTO Test1.Test VALUES ('60601','Chicago','US');
INSERT INTO Test1.Test VALUES ('60615','Delhi','INDIA');
```

![创建表](img/0af6d8eb97ca529e42d355dfb6672529.png)