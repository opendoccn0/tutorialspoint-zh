# Phalcon - 环境设置

* * *

**先决条件**- 我们需要此框架的 WAMP/LAMP/MAMP 或 XAMPP 堆栈。

以下是在 Windows 中安装 Phalcon 框架的步骤。

**步骤 1** - Phalcon 安装完全依赖于**dll**文件。DLL（动态链接库）创建 Phalcon 所需的包和插件。

以下链接用于下载 dll 文件 - [https://phalconphp.com/en/download](https://phalconphp.com/en/download)

![Phalcon Windows 版](img/3c2c661ef16fe4b024c6f03a0691349d.png)

**步骤 2** - 下载所需的 dll 文件。检查系统的适当配置并下载所需的 dll 文件。下载文件后，将**phalcon-php.dll**解压到**xampp**文件夹中的**/php/ext**中。

 ****步骤 3 - 编辑****php.ini 文件**中的路径，以与其他**.dll**文件类似的方式进行配置。

![法尔康 PHP](img/14e2562f8d53cb3bc719c9476cbe2059.png)

**步骤 4** - 编辑路径后，重新启动**xampp/wamp**堆栈。一旦正确设置了**dll**文件，它将在仪表板中清晰可见。

![dll文件](img/001ed94010b81d3bc46c6a88e0d855ef.png)

**步骤 5** - 下载软件包后，在系统属性中设置路径变量。

![设置路径](img/d2e6a0163914dcbecf5b436dde013e05.png)

**步骤 6** - **dll**文件和 Phalcon 工具一起帮助创建项目/Web 应用程序。用户可以通过命令提示符验证Phalcon框架是否已成功安装。输出将显示如下屏幕截图所示。

![Web应用程序](img/6482e2be0a3a78553ef09dfb07ca1987.png)

**步骤 7** - 收到必要的输出后，使用以下命令创建一个项目 -

```
phalcon create-project <project-name> 

```

将显示以下输出。

![输出](img/d52190e16652fab542fd7698b4166e0a.png)

**步骤 8** - Web 应用程序已成功创建。单击以下 URL - **http://localhost/demo1**

输出将显示如下屏幕截图所示。这是 Phalcon PHP 的欢迎页面。

![欢迎页面](img/3d6ec89eb2056fa26ffa05a93fb92977.png)**