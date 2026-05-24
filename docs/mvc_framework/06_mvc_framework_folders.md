# MVC 框架 - 文件夹

* * *

现在我们已经创建了一个示例 MVC 应用程序，让我们了解 MVC 项目的文件夹结构。我们将创建一个新的 MVC 项目来学习这一点。

在 Visual Studio 中，打开文件 → 新建 → 项目并选择 ASP.NET MVC 应用程序。将其命名为**MCFolderDemo**。

![创建MVC文件夹演示项目](img/c3f288a3a8f3dd80994281a1775d0387.png)

单击“确定”。在下一个窗口中，选择“Internet 应用程序”作为“项目模板”，然后单击“确定”。

![创建 MVC 互联网应用程序](img/efb87df4b44992054f6209c147056af9.png)

这将创建一个示例 MVC 应用程序，如以下屏幕截图所示。

![MVC 文件夹项目结构](img/f50ab365311dc7edb3653a2b2cef1c86.png)

**注意**- 该项目中存在的文件来自我们选择的默认模板。根据不同的版本，这些可能会略有变化。

## 控制器文件夹

该文件夹将包含所有控制器类。MVC 要求所有控制器文件的名称以 Controller 结尾。

在我们的示例中，Controllers 文件夹包含两个类文件：AccountController 和 HomeController。

![MVC 控制器](img/179293264177f46b97ceff743640bc18.png)

## 模型文件夹

该文件夹将包含所有用于处理应用程序数据的模型类。

在我们的示例中，Models 文件夹包含 AccountModels。您可以打开并查看此文件中的代码，以了解如何在我们的示例中创建用于管理帐户的数据模型。

![MVC模型](img/d527541b4c9dcd833ce43a1a8a24d726.png)

## 视图文件夹

该文件夹存储与应用程序显示和用户界面相关的 HTML 文件。它包含每个控制器的一个文件夹。

在我们的示例中，您将在 Views 下看到三个子文件夹，即 Account、Home 和 Shared，其中包含特定于该视图区域的 html 文件。

![MVC 视图](img/3dd48aa45239ea75b81ac54a32d58321.png)

## 应用程序_启动文件夹

该文件夹包含应用程序加载期间所需的所有文件。

例如，RouteConfig 文件用于将传入的 URL 路由到正确的控制器和操作。

![MVC 应用程序启动文件夹](img/231ed47da999971760c91a600aca72bd.png)

## 内容文件夹

该文件夹包含所有静态文件，例如 css、图像、图标等。

此文件夹内的 Site.css 文件是应用程序应用的默认样式。

![MVC 内容文件夹](img/24947737c8d0fe3b02d74bc18fbcf197.png)

## 脚本文件夹

该文件夹存放了项目中所有的JS文件。默认情况下，Visual Studio 添加了 MVC、jQuery 和其他标准 JS 库。

![MVC 脚本文件夹](img/25258b71cd0eb645463692aeaf9f4fbf.png)