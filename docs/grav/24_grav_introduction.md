# Grav - 管理员简介

* * *

**Grav 管理面板**插件是 Grav 的 Web 图形用户界面 (GUI)。它可以轻松创建和修改页面。它是一个可选插件，Grav 的有效工作并不完全依赖于此。管理员提供有限的视图以方便使用 Grav。

## 特征

以下是管理面板的功能 -

*   启用或禁用插件管理器列表中存在的插件。

*   您可以轻松创建、编辑、复制和删除页面。

*   最新页面更新列表显示在仪表板上。

*   只需一键点击即可轻松查看最新的可用更新。

*   使用搜索框从列表中查找特定页面。

*   它包括忘记密码的功能。

*   媒体文件可以通过拖放方法上传。

*   允许在正常和专家模式下通过 yaml 或表单进行编辑。

*   仪表板由站点活动、最新页面更新和维护状态组成。

*   它由 Ajax 支持的备份和清除缓存功能组成。

*   它由站点和系统配置管理组成。

*   由 GPM 提供支持的新插件和主题安装。

*   用户登录时提供自动密码加密功能。

*   它提供的代码编辑器可突出显示强大的语法和即时 Grav 支持的预览。

*   可以使用主题管理器来完成已安装的主题列表和配置。

*   它还管理登录的用户。

## 安装

要访问管理插件，我们需要运行**最新的 Grav**。您可以在 CLI（命令行界面）中运行以下命令。

```
$ bin/gpm selfupgrade -f

```

自**升级**用于将 Grav 更新到可用的最新版本。**-f**用于刷新GPM(Grav Package Manager)索引。

我们需要安装**admin**、**form**、**email**和**登录**插件，以使您的 admin 插件正常运行。由于所有插件都有依赖关系，安装admin插件时提示安装其他插件时需要您同意；这些插件可通过 GPM（Grav 包管理器）获得。[我们将在Grav - GPM](/grav/grav_gpm.htm)章节中详细了解 GPM 。

以下命令用于使用命令提示符安装管理插件。

```
$ bin/gpm install admin

```

## 手动安装

我们可以通过单独下载以下插件来手动安装管理面板 -

*   [行政](https://github.com/getgrav/grav-plugin-admin/archive/develop.zip)
*   [形式](https://github.com/getgrav/grav-plugin-form/archive/develop.zip)
*   [登录](https://github.com/getgrav/grav-plugin-login/archive/develop.zip)
*   [电子邮件](https://github.com/getgrav/grav-plugin-email/archive/develop.zip)

下载所有插件后，解压所有 zip 文件并将其存储在**<your_folder_name>/user/plugins**文件夹中。在Plugin文件夹中，可以存放具有唯一名称的插件；名称应与插件的功能相关。该文件夹可以重命名为**admin/**、**email/**、**form/**和**login/**。需要将Plugin文件夹中的四个插件全部存放在一起；否则管理面板将无法正常工作。

## 创建用户

我们可以使用命令行界面创建用户帐户。使用以下命令创建用户帐户。

```
$bin/grav newuser

```

否则，您还可以通过编写以下代码行手动创建用户帐户 -

```
email: admin@tutorials.com
access:
   admin:
      login: true
      super: true
   site:
      login: true
fullname: 'Tutorials Point'
title: tp
password: 'Password'

```

将以上行保存在**<your_folder_name>/user/account/admin.yaml**文件中。您用于保存上述代码的名称将是您的登录**用户名**，即 admin。您可以根据您的要求编辑**电子邮件**、**全名**、**标题**和**密码。**

## 用法

**您可以通过将浏览器指向localhost/<your_folder_name>/admin**来访问管理面板，您将看到如下所示的屏幕。**您可以按照创建用户**部分中指定的方式在 yaml 文件中设置**用户名**和**密码**。

**![重力简介](img/3bcb1d6d8b270e0d218541aa2851202d.png)**