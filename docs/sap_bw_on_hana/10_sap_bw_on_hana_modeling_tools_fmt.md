# SAP BW on HANA - 建模工具

您可以在系统上安装 BW 建模工具 - `SAP GUI`、`SAP HANA Studio`。要安装 BW 建模工具，您需要以下组件：

*   操作系统 Windows 7 或 Windows 8 或 Apple Mac OS X 10.8 或更高版本，或 Linux 发行版。
*   必须安装 Internet Explorer 7.0 或更高版本或 Firefox 4.0 或更高版本。
*   `SAP GUI` for Windows 7.3 或 `SAP GUI` for Windows 7.4 必须安装在本地驱动器上。您可以从 SAP Marketplace 下载此软件。
*   要与后端系统通信，您需要在本地系统上安装 Microsoft Runtime DLLs VS2010（适用于 Windows 操作系统）。
*   `SAP HANA Studio`（Windows 32 位或 64 位）SP08 或更高版本。

## 在 HANA Studio 中创建新的 BW 项目

打开 `SAP HANA Studio` 并创建一个新项目。转到 Windows → 打开透视图 → 其他。

![创建新的 BW 项目](img/f5e3bd2cedffab237084a78ac3badc45.png)

选择 BW Modeling → 单击“确定”，如下图所示。

![选择 BW 建模](img/abe0618831e9cee66c12ca136475d6bb.png)

接下来转到文件→新建→项目。

![转到文件](img/609b7390110d0960dee8c3d345a7cc38.png)

在下一个窗口中，选择 `SAP` 连接。您可以选择现有连接或手动定义连接来添加新连接。系统连接在 `SAP` 登录中维护。单击“确定”。

![SAP登录](img/2e3cf11c1ad20beaaf5a4274bb2f717d.png)

在下一个屏幕中，如下图所示，输入客户端、用户名和密码。点击下一步。

![输入身份验证](img/35a6415c2a356451e2612539891ea77c.png)

您可以输入项目名称并单击完成。

![输入项目名称](img/b72e98a43c21fe4c7ef5def3ddc4ed1a.png)

现在，右键单击新的根项目文件夹并选择“附加 `SAP HANA` 系统”。选择预配置的 `HANA` 系统 `HDB` 并单击完成。

![单击“完成”](img/bb2337adf1d2641177706a9b2c18cfca.png)

仅可附加已连接的 `SAP HANA` 系统。选择 `HANA` 系统→完成。

![选择HANA系统](img/ac83b2a848d8b275685eadc439e0d1a4.png)

要在 `InfoCube` 上定义 BW 查询，请在 BW 建模透视图中选择 `InfoCube`，右键单击并单击新建 → BW 查询，然后选择 `InfoProvider`。

![定义 BW 查询](img/a79f7427daa96714072c92fda4b29763.png)

输入名称和描述，然后单击完成。这是添加 BW 查询的方法。

![输入名称和描述](img/cc8ab2910782e954c30a9064e0d300c1.png)

您可以在 BW 查询中应用不同的函数。您可以应用过滤器、定义本地计算公式等。

![应用不同的功能](img/a416d2b02ac09b2f0d53d00c571cefe7.png)

要保存 BW 查询，请单击保存图标。

![保存 BW 查询](img/788dfdddd48c89fab0d1d9744467bb64.png)

要预览 BW 查询，请单击 `HANA Studio` 中的“BW 报告预览”。

![预览 BW 查询](img/c7efd667c8e97404c221c575dbfc11e8.png)