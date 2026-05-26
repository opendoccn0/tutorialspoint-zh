# Jenkins - Git 设置

对于本练习，您必须确保安装 Jenkins 的计算机存在 Internet 连接。在 Jenkins 仪表板（主屏幕）中，单击左侧的“管理 Jenkins”选项。

![Jenkins Git 设置](img/0444fd4facd4a2cf0aab2858547301cf.png)

## 安装 Git 插件

在下一个屏幕中，单击“管理插件”选项。

![管理Jenkins](img/bac049efc719d2b3146e2aed42c8a2a4.png)

在下一个屏幕中，单击“可用”选项卡。此选项卡将提供可供下载的插件列表。在“过滤器”选项卡中输入“Git 插件”。

![可用选项卡](img/ff2565706540509f880f3688b90ebdc7.png)

然后将过滤该列表。选中 `Git Plugin` 选项并单击“Install without restart”按钮。

![Git 插件](img/71ec04febce26ec53a33e469bcc75abe.png)

然后安装将开始，屏幕将刷新以显示下载状态。

![安装插件升级](img/c3c1c86defce51f146bd28196b69d5db.png)

## 重启 Jenkins

所有安装完成后，通过在浏览器中发出以下命令来重新启动 Jenkins：`http://localhost:8080/jenkins/restart`。

## 验证 Git 安装

Jenkins 重新启动后，Git 将作为配置作业时的选项可用。要进行验证，请单击 Jenkins 菜单选项中的“新建项目”。然后输入作业的名称，在以下情况下，输入的名称是“Demo”。选择“自由式项目”作为项目类型。单击“确定”按钮。

![新项目Jenkins](img/39555fe1b94727ed12d845123721820b.png)

在下一个屏幕中，如果浏览到“源代码管理”部分，您现在将看到“Git”选项。

![演示配置 Jenkins](img/1c0e4e6d7c6a69f09a2b0f0c70638bd2.png)