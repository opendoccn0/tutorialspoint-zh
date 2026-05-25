# SAP UI5 - 创建 UI5 项目

* * *

**步骤 1** - 要在 UI5 Developer Studio 中创建新项目，请转到文件 → 新建 → 项目。

![新项目 SAP](img/21e28c8d8cbc6840a0ecaaece4f4a1a9.png)

**步骤 2** - 输入项目名称、目标设备，然后创建初始视图。

![项目名称](img/3a99e3d9f987ee76e7b1985299ffa869.png)

**步骤 3** - 在下一个窗口中输入视图名称和视图类型，然后单击下一步。

![输入视图名称](img/89e3856e764b82b0f68e15dff304b4f6.png)

**步骤 4** - 在最后一个窗口中，您可以看到项目摘要。它向您显示项目属性。单击完成按钮创建项目。

![结束](img/a3a9a9ecdb15a0c706e1266512c65b0a.png)

**步骤 5** - 系统将提示您切换到 Java EE 视角。单击“是”，它将打开一个新的 UI5 项目窗口，其中包含初始视图 - JSView。

![UI5项目](img/d637ffe0611f0f83f96086d03031bc43.png)

**步骤 6** - 现在要向此视图添加 Shell，您可以使用库 sap.ui.ux3.Shell()。

![图书馆SAP](img/536e6d385050a9e2a554f7844e964fb7.png)

**步骤 7** - 由于 Shell 不是 sap.ui.commons 的一部分，因此您需要添加 sap.ui.ux3 库。您可以将其他库添加到 data-sap-ui-libs。

![数据 SAP UI 库](img/67d990197e213b4bdfb3d42f0019b1fb.png)

要运行应用程序，您有两种选择 -

*   在服务器上运行
*   在 web 应用程序上运行

建议在服务器上运行，因为它有固定端口，不像在具有一次性随机端口的 Web 应用程序上运行。

![随机端口](img/d60395226977d7302cbfc90ebad1cc24.png)

## SAP UI5 ─ 配置

如下表所示，您可以在 SAP UI5 中定义各种配置属性 -

![配置](img/7cfaea90119f26f45f5a3328fa5b7649.png)

## 核心功能

SAP UI5 中的核心功能如下：

*   **Sap.ui.getCore()** - 用于获取核心实例。

*   **Sap.ui.getCore().byid(id)** - 用于获取使用 id 创建的 UI5 控件的实例。

*   **Sap.ui.getCore().applyChanges()** - 用于立即执行和渲染 UI5 控件的更改。

*   **jQuery.sap.domById(id)** - 用于获取任何带有 id 的 HTML 元素。如果存在带有 id 的 UI5 控件，则返回的元素是 UI5 控件最顶层的 HTML 元素。

*   **jQuery.sap.byId(id)** - 用于返回具有指定 ID 的 DOM 元素的 jQuery 对象。