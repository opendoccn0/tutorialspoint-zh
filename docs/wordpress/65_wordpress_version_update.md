# WordPress - 版本更新

* * *

在本章中，我们将学习如何在 WordPress 中更新版本。在这里，我们将通过管理面板将WordPress升级到最新版本。

以下是更新 WordPress 版本的几个简单步骤。

**步骤 (1)** - 单击**“请立即更新”**，如以下屏幕所示。

![WordPress 版本更新](img/c7712275c500812f06987094f20cfa88.png)

当 WordPress 有可用的新版本时，您将在 WordPress 管理面板中收到通知。更新前，建议保留WordPress备份。

**步骤 (2)** - 单击更新链接后，将显示以下页面。单击**立即更新**按钮。

![WordPress 版本更新](img/e8002072c12de6238cb4867133e3ba62.png)

**步骤 (3)** - 在 WordPress 升级过程中将显示以下消息。

![WordPress 版本更新](img/069c1068ae159fddd083d9d7dfd6f1df.png)

**注意**- 更新版本时，如果出现错误：

> *致命错误：第 1597 行的 C:\your wordpress 文件夹\wp-includes\class-http.php 中超出了最大执行时间 30 秒*

那么你需要采取以下行动 -

*   打开**WordPress 文件夹 → wp-includes 文件夹**

*   打开*class-http.php*文件并在开头添加以下行 - *set_time_limit (0);*

*   保存文件。

现在您的 WordPress 已成功升级。