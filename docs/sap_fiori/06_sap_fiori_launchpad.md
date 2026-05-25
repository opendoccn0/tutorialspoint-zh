# SAP Fiori - 启动板

* * *

SAP Fiori Launchpad 被称为移动和桌面设备上 Fiori 应用系统的入口点。它包含 Fiori 系统中的各种图块。磁贴是用于访问不同 Fiori 应用程序的方形对象。对这些图块的访问基于用户角色。

SAP Fiori 磁贴在多种设备类型上运行，并为业务应用程序（例如事务、分析、情况说明书、智能业务应用程序）提供单点访问。

## SAP Fiori Launchpad - 主要事实

SAP Fiori Launchpad 的要点如下。

*   基于 Web 的入口点，可跨平台和设备使用 SAP 业务应用程序。

*   以开箱即用的方式交付给 I HTML 客户端。

*   使用主题、搜索集成、定制等功能为最终用户提供高生产力。

*   为使用多种设备类型的最终用户提供单一入口点。

![发射台](img/691b2234ef9914a3d610e368afbf2efe.png)

## SAP Fiori Launchpad 如何工作？

当您启动 Fiori Launchpad 时，它仅显示**fiorilaunchpad.html**作为 URL 的末尾。这是因为**fiorilaunchpad.html**是加载到浏览器的唯一 HTML 文档，使其成为唯一的**SAPUI5**根应用程序。

如果您是使用启动页面的客户，则情况有所不同，因为启动页面为每个应用程序都有一个index.html。此更改通过允许页面导航和转换提供了更全面的用户体验。

### Fiori Launchpad – 主要优点

下面列出了使用 SAP Fiori Launchpad 可以实现的主要优势。

*   能够定义某些角色或角色的应用程序使用情况
*   一个主页
*   个性化
*   反应能力
*   单点登录
*   主题化
*   搜索
*   书签
*   页面/导航转换

### SAP Fiori Launchpad – 关键值

*   **简单**- 直观、简单且连贯的用户体验。

*   **基于角色**- 简化的基于角色的导航和业务功能访问。

*   **情境化**——实时、情境化和个性化访问。

*   **响应式**- 跨设备、版本和渠道的消费，具有单一的用户体验。

*   **多平台**- 计划在多个平台上运行 - ABAP（现已推出）、SAP Portal、SAP HANA Cloud Portal 和 HANA。

## 启动板的配置

要查看任何 SAP Fiori 应用程序的实施步骤和要求，请访问**help.sap.com/Fiori**。

要检查 SAP 帮助页面的 URL，请转至 Google.com 并输入应用程序名称。

![SAP Fiori 应用程序实施](img/ec367125b4fca1f29c8a73669d1e4674.png)

![应用程序实施时间表](img/93f80ec912fb99815835a5180709b732.png)

**这是 Launchpad 中“我的时间表”**应用程序的前端组件，用于激活 SAP Fiori UI5 应用程序 -

![我的时间表](img/bf4257f711b0b0f8ee2d104f3f7cf687.png)

### 如何检查 Fiori Apps URL 和 SAP UI5 组件

使用 SAP 登录登录到前端服务器并运行 T 代码：**SICF**

![Fiori前端](img/f68acc5c4c183355fdb618b2e75e0f22.png)

![SICF](img/0eea6610b6a8def009f3f0f5bca4b300.png)

将打开一个新窗口。单击**执行**并转到下面提到的路径 -

Default_host → SAP → bc → ui5_ui5 → sap → 搜索**hcm_ts_cre**并双击。

![执行窗口](img/ad56048d3a78b834e8c87db6d0f87afa.png)

![默认主机窗口](img/64400dfa305be21a175eeca32095f705.png)

![检查文件 hcm_ts_cre](img/da65967be7f54dcaf682ab732480fdb9.png)

**您可以看到“我的时间表”**应用程序的 URL 路径。将此路径复制到记事本并删除默认主机并在最后添加服务名称。

![更改服务](img/a9eeacb46918fa3182aaaf208e47f467.png)

![代码](img/ef2826f7ed8489b1bd5d9fd4ab9900ad.png)

现在运行 T 代码：**SE80**

![SE80](img/701b9247d394c1c38841adfd8ae1faa6.png)

将打开一个新窗口。**输入BSP**应用程序的名称和**UI5**应用程序名称，然后单击显示按钮，如下所示 -

![菲律宾央行申请](img/d133149c4b93d789af4bd49acd252016.png)

转到**componenet.js**并记下组件名称。

![组件JS](img/6ede4ecfeb96ceac76cd8476bd7df544.png)

![记事本窗口](img/9bcc70995fad264d3edb87fb293de88c.png)

现在，要配置 Launchpad，请使用**T 代码： LPD_CUST**并转到**New Launchpad**。

![LPD_CUST](img/52875f087d86287ed572b5094071895e.png)

![新启动板](img/16cce0a5afb083648bfc6c6c7dbb49a6.png)

输入标签**“角色”、“实例”、“说明”**的详细信息，然后单击**“继续”和“是”**。

![新的启动板窗口](img/9c04f40950c3c0161526261d2b7e467f.png)

将打开一个新窗口。单击新的应用程序。

![新申请窗口](img/795886d5016357b2ce443084a604078f.png)

输入详细信息；链接文本、应用程序类型、URL，然后单击**“显示高级参数”**。

![链接详情](img/7642e3c8146d4138b52e13c1882a5df0.png)

![高级参数窗口](img/a0cc7fb938874127ef035addc9d9fd14.png)

输入详细信息、应用程序别名和 SAP UI5 组件名称，然后单击顶部的**“保存”按钮。**

![应用相关参数](img/34b190625f0e9129bc2b15d9751ebab8.png)

您可以通过转到启动板设计器并选择**创建目标映射**来为此创建一个图块。

单击**加**号并输入图块的名称，然后单击**保存**。

![目标映射](img/210863bcb6d602ca1c36bc464fa7ebdb.png)

![保存目标映射](img/9b1922f5aaa225057ff13eede400e3e3.png)

下一步是创建目标映射。转至目标映射并单击**创建目标映射**。

![创建目标映射](img/c4c5a537563cb80dd0003f2ff4b17f3c.png)

将打开一个新窗口。输入如下图所示的详细信息。

![目标映射窗口](img/30f60f6b0b649ddc21f920236b84e085.png)

## 在启动板中创建目录和图块

我们已经了解了目标映射是如何完成的。下一步是创建图块。

转到磁贴选项卡并单击“+”号，然后选择要创建的磁贴类型并输入详细信息。

![平铺选项卡](img/d12071d80b05eff077fe5d79f1419073.png)

选择静态图块后，输入详细信息并单击保存图标。

![静态瓷砖](img/6dddcc4f9be382175958d764f9e121de.png)

要为其分配角色，请转到前端系统并使用事务**PFCG**。

![PFCG](img/2d94d65055d824ecec14527b640a97da.png)

输入角色名称。单击单个角色并保存。接下来，单击“菜单”选项卡。

![创建角色](img/9285ae333fd200bd9450ab7277240c44.png)

![分配图块目录窗口](img/39f78b7c3d88abbcfc43b6fa407b3eb1.png)

转到“用户”选项卡，输入要使用的用户详细信息，以访问启动板并保存。

要将目录添加到启动板中的组，请登录启动板并选择平铺目录。

选择您创建的目录，然后单击“+”号以添加到组中。

![平铺目录窗口](img/6b4a3fda6a1894efcdb94fcfbc54643e.png)

如果您选择**“我的家”**作为组名称，请返回 Launchpad 主页，那里将显示**“我的时间”磁贴。**

![启动页面主窗口](img/e1321cc5aaba7bb2629b55df61b94cad.png)

这是我们配置 Launchpad 并在 Launchpad 设计器中创建新目录和图块的方法。