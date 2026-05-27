# Splunk - 环境

* * *

在本教程中，我们的目标是安装企业版。该版本可免费评估 60 天，并启用所有功能。您可以使用以下链接下载安装程序，该链接适用于 Windows 和 Linux 平台。

[https://www.splunk.com/en_us/download/splunk-enterprise.html。](https://www.splunk.com/en_us/download/splunk-enterprise.html)

## Linux版本

Linux版本是从上面给出的下载链接下载的。我们选择 `.deb` 软件包类型，因为安装将在 Ubuntu 平台中完成。

我们将通过一步一步的方法来学习这一点 -

### 步骤1

下载 `.deb` 包，如下面的屏幕截图所示 -

![Linux安装1](img/dcf2d74c5e9cfca9e2caa02aa8cdb7a0.png)

### 第2步

转到下载目录并使用上面下载的软件包安装 Splunk。

![Linux安装2](img/ca6d01b11857ad852e7d9169da9d5834.png)

### 步骤3

接下来，您可以使用以下带有接受许可证参数的命令来启动 Splunk。它将要求您提供并记住管理员用户名和密码。

![Linux安装3](img/a1d575dbcf6c560b62a9af9b5ea1c746.png)

### 步骤4

Splunk 服务器启动并提及可访问 Splunk 界面的 URL。

![Linux安装4](img/8cf43329a2963254358d4fbca9e10660.png)

### 步骤5

现在，您可以访问 Splunk URL 并输入在步骤 3 中创建的管理员用户 ID 和密码。

![Linux安装5](img/5e6fa5cd5ba1de6916a130fd466c354d.png)

## Windows版本

Windows 版本可作为 `msi` 安装程序使用，如下图所示 -

![安装1](img/05e1a78990f8129ec9a5bb31110e7905.png)

双击 `msi` 安装程序即可直接安装 Windows 版本。为了成功安装，我们必须做出正确选择的两个重要步骤如下。

### 步骤1

当我们将其安装在本地系统上时，请选择本地系统选项，如下所示 -

![安装2](img/72e6bc79d9787a4c822a8900cac1fdf7.png)

### 第2步

输入管理员密码并记住它，因为它将在以后的配置中使用。

![安装3](img/91604f9d30f22f06d45e9b517683eff3.png)

### 步骤3

在最后一步中，我们看到 Splunk 已成功安装，并且可以从 Web 浏览器启动它。

![安装4](img/81a0bd581e52b3701d610798f47bbb14.png)

### 步骤4

接下来，打开浏览器并输入给定的 URL `http://localhost:8000`，然后使用管理员用户 ID 和密码登录 Splunk。

![安装5](img/e5670e25f2c1a64dbf9de3af7d7624fc.png)