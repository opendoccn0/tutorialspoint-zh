# TestLink - 安装

* * *

在安装 `TestLink` 之前，需要注意以下几点。

*   `TestLink` 是一个网络应用程序；它向属于同一公司/项目的个人或一组请求的用户提供私人网站。

*   `TestLink` 可以在服务器端运行。

*   `TestLink` 是一个基于 `PHP` 的应用程序，支持所有操作系统平台，例如 `Windows`、不同版本的 `Linux`、`MAC` 等。

*   `TestLink` 支持 `Chrome`、`IE`、`Mozilla`、`Safari` 等所有著名浏览器。

## 系统要求

由于 `TestLink` 是一个 `Web` 应用程序，因此它遵循客户端/服务器的概念。这意味着 `TestLink` 可以集中安装在服务器上，用户可以通过网络浏览器使用任何计算机上的网站与其进行交互。

*   **Web 服务器** - `TestLink` 支持 `Apache 2.2.2.1`。但是，它可以与任何最新的 `Web` 服务器软件配合使用。`TestLink` 仅使用 `.php` 文件。仅使用 `.php` 扩展名配置 `Web` 服务器。

*   **PHP** - `Web` 服务器应该支持 `PHP`。它可以作为 `CGI` 或任何其他集成技术安装。建议使用 `5.3.8` `PHP` 版本。

*   **强制性 PHP 扩展** - `RDBMS` 的扩展包括 `mysqli`、`pgsql`、`oci8`、`sqlsrv`。`Unicode` – `UTF-8` 支持需要 `Mbstring`。

*   **可选扩展** - `Curl`、`GD`、`Fileinfo`

*   **数据库** - `TestLink` 需要数据库来存储其数据。推荐使用 `MySQL (5.5.16)`。

*   **FileZilla FTP 服务器** - `FileZilla FTP` 服务器 `0.9.39` 需要安装 `XAMPP` 作为可选。

您可以手动或通过自动过程单独安装所有要求以使用 `TestLink`。

## 安装系统要求

如果用户对安装过程有必要的了解，则用户可以在继续进行 `TestLink` 之前将所有讨论的要求单独安装。

或者，有许多可用的一体化软件包，可以通过 `.exe` 文件自动安装在系统中。在这里，我们将借助 `XAMPP` 轻松安装先决条件。

**步骤 1** - 转到[https://www.apachefriends.org/index.html](https://www.apachefriends.org/index.html)并单击 `XAMPP for Windows`，如以下屏幕截图所示。

![Step1 系统安装](img/add32d52a786ec2dd4401bed9be70970.png)

**步骤 2** - 将显示一个弹出窗口以保存文件。单击“保存文件”。它将开始下载文件。

![Step2 系统安装](img/20e093b49ef2f04a11c7337e48d04329.png)

**步骤 3** - 运行`.exe`文件以运行安装向导。单击 `.exe` 文件后，将显示 `XAMPP` 安装向导，如下图所示。点击下一步。

![Step3 系统安装](img/be0c478d6f53b8aea459cfa4b006c091.png)

**步骤 4** - 接下来，向导显示将安装的所有组件文件（如以下屏幕截图所示）。选择组件后单击“下一步”。

![Step4 系统安装](img/1e99f4d93b886be066bc5bd2c18d4eb8.png)

**步骤 5** - 提供将安装 `XAMPP` 的文件夹名称，然后单击下一步。

![Step5 系统安装](img/a390bf70e147e3576cd0aba8162ed734.png)

**步骤 6** - 显示准备安装向导。单击“下一步”开始安装。

![Step6 系统安装](img/a2ec86db8b8c86bce5f5013bfcf96e2b.png)

**步骤 7** - 安装成功后，将提示启动控制面板。选中该复选框并单击“完成”。它将打开 `XAMPP` 控制面板，如以下屏幕截图所示。

![Step7 系统安装](img/4c4249c5caa2d153e1bd9e3fe56358c3.png)

**步骤 8** - 单击 `TestLink` 所需的 `Apache` 和 `MySQL` 的“开始”按钮，如上面的屏幕截图所示。

**步骤 9** - 要验证所有先决条件（例如 `Apache`、`PHP` 和 `MySQL`）是否已正确安装，请导航到任何浏览器并输入`http://localhost`。然后，按 `Enter` 键。

**步骤 10** - 它将显示 `XAMPP` 的仪表板。单击屏幕截图右上角的 `phpAdmin`。

![Step10 系统安装](img/6b3df39ef17cbbfba1a88e824e9c069f.png)

它将显示常规设置、应用程序设置、数据库详细信息、`Web` 服务器和 `phpMyAdmin`，如下图所示。

![Step11 系统安装](img/b6bd57dcf37e5e3785ee332f9e064766.png)

如果安装不正确，则不会显示此页面。至此，所有先决条件都已成功安装在系统中。

## 安装并启动 TestLink

成功安装 `XAMPP` 后，我们需要使用 `TestLink`。

**步骤 1** - 转到[https://sourceforge.net/projects/testlink/](https://sourceforge.net/projects/testlink/)并单击“下载”。

![Step1 安装启动](img/2eb89ff8f8a11e6e5a349a5128cba5f1.png)

**步骤 2** - 现在解压缩下载的`.tar`文件并将文件夹名称重命名为 `TestLink`。

**步骤 3** - 转到安装它的 `XAMPP` 文件夹并导航到 `htdocs` 文件夹。将 `TestLink` 文件夹放置在此处，如以下屏幕截图所示。

![Step3 安装启动](img/e142997135e29f882f6efc9831abae9a.png)

**步骤 4** - 转到 `TestLink` 包并打开“config.inc.php”文件，更新路径“`$tlCfg→log_path`”和“`$g_repositoryPath`”如下 -
```
$tlCfg→log_path = 'D:/xampp/htdocs/testlink/logs/';
$g_repositoryPath = 'D:/xampp/htdocs/testlink/上传区/';
```

**步骤 5** - 现在打开浏览器并在导航栏中输入`http://localhost/Testlink`并按 `Enter`。它将显示 `TestLink` 的安装页面。

**步骤 6** - 单击“新安装”。

![Step6 安装启动](img/17e7822bbb75c90e7d0062835a561637.png)

**步骤 7** - 选中条款和条件复选框，然后单击“继续”按钮。

![Step7 安装启动](img/2bb1829cee73c95bd2b92ba19bd97da9.png)

系统将检查先决条件以确保一切正常。底部将出现“继续”按钮，否则将显示错误消息。

**步骤 8** - 单击“继续”，如以下屏幕截图所示。

![Step8 安装启动](img/304a6591c79a04f02ae1855863b1a206.png)

**步骤 9** - 在下一步中，需要数据库管理员和管理员密码来定义 `MySQL` 访问。`TestLink` 管理员用户名/密码可以是用户给出的任何内容。
数据库登录名/密码：`root`/`<空>`（`xampp` 的默认 `MYSQL` 登录名/密码）

**步骤 10** - 单击“处理 TestLink 设置”按钮。您应该看到 `TestLink` “安装成功！” 正在显示消息。

![Step10 安装启动](img/acecba7cd40c5d277645497620e07b76.png)

**步骤 11** - 现在再次导航到`http://localhost/testlink`
您将看到登录页面，如以下屏幕截图所示。

![Step11 安装启动](img/3363ee4e72c98cf742bcf68327c93eeb.png)