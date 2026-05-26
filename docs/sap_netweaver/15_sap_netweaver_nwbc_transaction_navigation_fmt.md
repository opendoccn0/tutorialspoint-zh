# NWBC 交易与导航

提供了不同的系统事务代码，您可以使用它们来访问和管理 ABAP 系统中的 NetWeaver Business Client。使用交易代码，`交易：NWBC`

当您在 ABAP 系统中运行此事务时，这将在浏览器中启动“启动 URL”，并且将启动一个单独的浏览器实例。

![交易 NWBC](img/9888d26b7e1f62f351dd115570f69394.png)

如果您的 HTTP 服务未配置/激活，您在运行事务时将收到以下消息：`NWBC`

![无效的 HTTP](img/b016c669d8523a8c6440ff2e0e23d2e0.png)

## 解决 HTTP 服务问题

要解决此问题，您必须运行`Transaction SMICM`。单击转至 → 服务。选择 HTTP 服务、服务 → 激活。

![交易中芯国际](img/fae49b5e410a239d637874f7e217de9c.png)

## 启动方式

当您在ABAP系统中运行NWBC事务时，它会显示系统上所有驾驶舱的列表以及关联角色的列表。

第一个图标或带有前导斜杠的链接将打开 HTML 格式的 NWBC。

第二个图标或不带前导斜杠的链接将打开 NWBC 桌面工具。

![启动 NetWeaver](img/e95b9ebd3d8a73855e38427b7dc09eed.png)

**注意**- 使用`事务 NWBC`，`类 CL_GUI_HTML_VIEWER`始终在浏览器（Microsoft Internet Explorer）中启动 URL，即使另一个浏览器被定义为系统上的默认浏览器。

这是因为该类包含额外的逻辑，用于在启动时将身份验证信息从正在运行的 SAP GUI 会话注入到 Internet Explorer (IE) 实例中。因此，客户端将在 Internet Explorer 浏览器中使用相同的用户名打开。