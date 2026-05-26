# 螳螂 - 安装

Mantis 是一个网络应用程序，为属于同一公司/项目的个人或一组请求的用户提供私人网站。

Mantis 可以在服务器端运行。它是一个基于PHP的应用程序，支持所有操作系统平台，如Windows、不同版本的Linux、MAC等。它还支持移动浏览器以及移动视图。

## 系统要求

由于 Mantis 是一个 Web 应用程序，因此它遵循客户端/服务器的概念。这意味着，Mantis 可以集中安装在服务器上，用户可以通过网络浏览器使用任何计算机上的网站与其进行交互。

*   **Web 服务器** - Mantis 使用 Microsoft IIS 和 Apache 进行了测试。但是，它可以与任何最新的 Web 服务器软件配合使用。Mantis 仅使用`.php`文件。仅使用`.php`扩展名配置 Web 服务器。
*   **PHP** - Web 服务器应该支持 PHP。它可以作为 CGI 或任何其他集成技术安装。
*   **强制 PHP 扩展** - RDBMS 的扩展包括 `mysqli`、`pgsql`、`oci8`、`sqlsrv`。Unicode - UTF-8 支持需要 `mbstring`。
*   **可选扩展** - `Curl`、`GD`、`Fileinfo`。
*   **数据库** - Mantis 需要一个数据库来存储其数据。MySQL 和 PostgreSQL 均支持 RDBMS。
*   **客户端要求** - Firefox 45 及更高版本、IE 10 及更高版本、Chrome、Safari 和 Opera。

用户可以手动或自动单独安装所有要求以使用 Mantis。

## 安装系统要求

如果用户对安装过程有足够的了解，则可以在继续 Mantis 之前将所有要求单独安装。

或者，有许多可用的一体化软件包，具有所有要求，并且可以通过 exe 文件自动安装在系统中。在这里，我们将借助 XAMPP 轻松安装先决条件。

**步骤 1** - 转到 [https://www.apachefriends.org/index.html](https://www.apachefriends.org/index.html) 并单击 XAMPP for Windows，如以下屏幕截图所示。

![XAMPP](img/d435089b1f6bec478692a5374861ced2.png)

**步骤 2** - 将显示一个弹出窗口以保存文件。单击“保存文件”。它将开始下载文件。

![打开XAMPP](img/03448f64938378f3faea11584f22a7e6.png)

**步骤 3** - 运行`.exe`文件以运行安装向导。单击`.exe`文件后，将显示 XAMPP 安装向导。点击下一步。

以下屏幕截图显示了 XAMPP 设置向导。

![XAMPP 设置](img/25c9114e28f992f67820acd76a904145.png)

**步骤 4** - 下一个向导显示将安装的所有组件文件，如以下屏幕截图所示。选择组件后单击“下一步”。

![选择组件](img/ba00e91980311d9a9395786c80747cb2.png)

**步骤 5** - 提供将安装 XAMPP 的文件夹名称，然后单击下一步。

![安装文件夹](img/9c75c81f183448c879171119e5518e8b.png)

显示准备安装向导。

**步骤 6** - 单击“下一步”开始安装。

![准备安装](img/a98ebf0161776e532dd2f431420ad8ee.png)

**步骤 7** - 安装成功后，它会要求启动控制面板。选中复选框并单击完成。它将打开 XAMPP 控制面板，如以下屏幕截图所示。

![XAMPP控制面板](img/97b040a4686be6de8d458e016d81d92e.png)

**步骤 8** - 单击 Apache 和 MySQL 的“开始”按钮，这是 Mantis 所需的，如上面的屏幕截图所示。

**步骤 9** - 要验证所有先决条件（例如 Apache、PHP 和 MySQL）是否已正确安装，请导航到任何浏览器，输入`http://localhost`并按 Enter。它将显示 XAMPP 的仪表板。点击右上角的 phpMyAdmin，如下图所示。

![XAMPP 仪表板](img/702bdb6b1cc03e9802aa41a659dff8d3.png)

下一个屏幕截图将显示常规设置、应用程序设置、数据库详细信息、Web 服务器和 phpMyAdmin。

![php我的管理员](img/3e1f37ba692515ceeb603b3402b2198b.png)

如果安装不正确，则不会显示此页面。至此，所有先决条件都已成功安装在系统中。

## 安装并启动 Mantis

**步骤 1** - 要下载 Mantis，请访问 [https://www.mantisbt.org/](https://www.mantisbt.org/) 并单击下载。

![下载螳螂](img/c9e16530c12e95177637a04b8eac4064.png)

**步骤 2** - 单击下一页上的“下载”，如以下屏幕截图所示。

![点击下载](img/b4b99750214274e8c299e1b4ac36775b.png)

**步骤 3** - 再次单击“下载”（如以下屏幕截图所示）并保存`.zip`文件。

![下载点击](img/fa097cd6268287a437e8b001ea78ef68.png)

**步骤 4** - 转到安装它的 XAMPP 文件夹并导航到 htdocs 文件夹。解压下载的 mantis 并将其放置，如下图所示。

![XAMPP文件夹](img/7af22ef4f27f3d742f1930d3476c9d0d.png)

**步骤 5** - 将文件夹名称 `mantis 2.5.1` 重命名为 `mantis` 以获得更好的 URL。

**步骤 6** - 现在打开浏览器并在导航栏中输入`http://localhost/mantis`并按 Enter。它将显示 mantis 的索引，如下图所示。单击 `mantis-2.5.1`。

![螳螂指数](img/8e44a2ec589db17c0c5819b9504815bf.png)

它将显示预安装页面，如下图所示。

![预安装页面](img/225f69ac75e070f7b836b47b1135361d.png)

**步骤 7** - 转到安装部分并根据需要进行更改。然后，单击“安装/升级数据库”按钮。

![安装部分](img/c36db510d6c66ffc386ab97c2515814c.png)

安装完成后，会显示检查安装页面，并会标记为 Good，即 Mantis 安装正确。

**步骤 8** - 要启动 mantis，请使用 URL `http://localhost/mantis` 并单击 `mantis-2.5.1`。它将显示 Mantis 的登录页面，如下图所示。

**注意** - 在使用 URL 之前，请确保 Web 服务器和数据库都在运行，否则将显示加载页面错误。

![登录页面](img/45a36a313bf1ead73de13124e93ab550.png)

**步骤 9** - 提供用户名“管理员”，然后单击登录。它会要求输入密码。使用“root”作为密码，然后单击登录。

![管理员点击登录](img/215e6e761b6c11dc29e2a95dab2f3f0b.png)

登录成功后，会显示 Mantis 的 Dashboard。