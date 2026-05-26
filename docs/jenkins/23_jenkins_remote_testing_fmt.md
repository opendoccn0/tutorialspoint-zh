# Jenkins - 远程测试

Web 测试（例如 `selenium` 测试）可以通过主从机和 `selenium` 套件插件安装在远程从机上运行。以下步骤显示如何使用此配置运行远程测试。

## 步骤 1
确保您的主从配置到位。转到您的 Jenkins 主服务器。转到 `管理 Jenkins` → `管理节点`。

![Jenkins远程测试](img/68811fe29048dabe115ad2742ada38cc.png)

在我们的节点列表中，`DXBMEM30` 标签是从机。在这个例子中，主机和从机都是 `windows` 机器。

![节点列表](img/5a03a1cb09b5057e2e39c1167766ff02.png)

## 步骤 2
单击 `DXBMEM30` 从机的配置。

![配置从机](img/687d44934538af5d605b8ca4dfad8577.png)

## 步骤 3
确保启动方法设置为“通过 `Java Web Start` 启动从属代理”。

![启动从属代理](img/cc0cd28a3da8e87b5eae2df821ccbcb6.png)

## 步骤 4
现在转到您的从机，然后从那里打开 Jenkins 主实例的浏览器实例。然后转到 `管理 Jenkins` → `管理节点`。转到 `DXBMEM30` 并单击。

![远程测试管理节点](img/b931b0ee1cef20bb8826039de7dcdb82.png)

## 步骤 5
单击 `DXBMEM30` 实例。

![DXBMEM30 实例](img/833ae0353c4be1ee490bfb21361bcb5c.png)

## 步骤 6
向下滚动，您将看到“启动”选项，即启动“`Java Web Start`”的选项。

![Java网络启动](img/30fcb833378d4e469355f72dd85fab9c.png)

## 步骤 7
您将看到安全警告。单击“接受”复选框，然后单击“运行”。

![安全警告](img/d318be1433356da8d0013ffb5546a716.png)

您现在将看到 `Jenkins Slave` 窗口打开并已连接。

![Jenkins 从属窗口已连接](img/4ba380198abff01c4f4e46f4fa24a9de.png)

## 步骤 8
配置测试以在从属设备上运行。在这里，您必须确保正在创建的作业专门用于运行 `Selenium` 测试。

在作业配置中，确保选择 `限制此项目可以运行的位置` 选项，并在标签表达式中输入从节点的名称。

![配置](img/bf88c6a97844a78f287e3f5f60734af8.png)

## 步骤 9
确保您的作业的 `Selenium` 部分已配置。您必须确保 `Sample.html` 文件和 `selenium-server.jar` 文件也存在于从属计算机上。

![配置Selenium](img/360da8ae1b98eb47fc95964f6a8b05b8.png)

完成上述所有步骤并单击“构建”后，该项目将按预期在从机上运行 `Selenium` 测试。