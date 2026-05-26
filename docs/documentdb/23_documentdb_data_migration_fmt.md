# DocumentDB - 数据迁移

---

通过DocumentDB数据迁移工具，您可以轻松地将数据迁移到DocumentDB。DocumentDB 数据迁移工具是一个免费的开源实用程序，您可以从 Microsoft 下载中心[https://www.microsoft.com/下载](https://www.microsoft.com/enus/download/details.aspx?id=46436)

迁移工具支持许多数据源，下面列出了其中一些 -

*   [`SQL服务器`](/documentdb/documentdb_sql_server.htm)
*   [`JSON 文件`](/documentdb/documentdb_json_files.htm)
*   [`逗号分隔值的平面文件 (CSV)`](/documentdb/documentdb_csv.htm)
*   MongoDB
*   Azure 表存储
*   亚马逊动态数据库
*   HBase，甚至其他 DocumentDB 数据库

下载 DocumentDB 数据迁移工具后，解压`zip`文件。

您可以在此文件夹中看到两个可执行文件，如以下屏幕截图所示。

![可执行文件](img/a1749e2cf38f8d3a0f616222a73b73b4.png)

首先是`dt.exe`，它是具有命令行界面的控制台版本，然后是`dtui.exe`，它是具有图形用户界面的桌面版本。

让我们启动 GUI 版本。

![启动GUI版本](img/e7986d3daf0d28540161e8af35f82c6a.png)

您可以看到欢迎页面。单击“下一步”进入源信息页面。

![来源信息页面](img/a3eaceae80693d28cb7ca5dc78e168a6.png)

您可以在此处配置数据源，您可以从下拉菜单中看到许多支持的选项。

![指定源信息](img/508952905fe008c96b356b2c7319d460.png)

当您做出选择时，“源信息”页面的其余部分会相应更改。

使用 DocumentDB 数据迁移工具将数据导入 DocumentDB 非常容易。我们建议您练习上述示例并使用其他数据文件。