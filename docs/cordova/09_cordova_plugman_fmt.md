# 科尔多瓦 - 普拉格曼

Cordova Plugman 是一个有用的命令行工具，用于安装和管理插件。如果您的应用程序需要在某一特定平台上运行，您应该使用`plugman`。如果你想创建一个**跨平台**应用程序，你应该使用`cordova-cli`，它将修改不同平台的插件。

## 第 1 步 - 安装 Plugman

打开**命令提示符**窗口并运行以下代码片段来安装`plugman`。

```bash
C:\Users\username\Desktop\CordovaProject>npm install -g plugman
```

## 第 2 步 - 安装插件

为了了解如何使用`plugman`安装Cordova插件，我们将以Camera插件为例。

```bash
C:\Users\username\Desktop\CordovaProject>plugman install --platform android --project platforms\android --plugin cordova-plugin-camera
plugman uninstall --platform android --project platforms\android --plugin cordova-plugin-camera
```

我们需要考虑三个参数，如上所示。

*   `--platform` - 我们正在使用的平台（android、ios、amazon-fireos、wp8、blackberry10）。
*   `--project` - 构建项目的路径。在我们的例子中，它是`platforms\android`目录。
*   `--plugin` - 我们要安装的插件。

如果设置有效的参数，命令提示符窗口应显示以下输出。

![Plugman 安装 CMD 输出](img/0027ba52ea17dad5f93b63cad176921f.png)

## 附加方法

您可以使用类似的**卸载方法**。

```bash
C:\Users\username\Desktop\CordovaProject>plugman uninstall --platform android --project platforms\android --plugin cordova-plugin-camera
```

命令**提示符**控制台将显示以下输出。

![Plugman 卸载 CMD 输出](img/b7ee6c66acd16d9fb21cda013d4a2430.png)

`Plugman`提供了一些可以使用的附加方法。下表列出了这些方法。

| 序列号 | 方法及详情 |
| :--- | :--- |
| 1 | `install` 用于安装 Cordova 插件。 |
| 2 | `uninstall` 用于卸载 Cordova 插件。 |
| 3 | `fetch` 用于将 Cordova 插件复制到特定位置。 |
| 4 | `prepare` 用于更新配置文件以帮助JS模块支持。 |
| 5 | `adduser` 用于将用户帐户添加到注册表。 |
| 6 | `publish` 用于将插件发布到注册表。 |
| 7 | `unpublish` 用于从注册表取消发布插件。 |
| 8 | `search` 用于在注册表中搜索插件。 |
| 9 | `config` 用于注册表设置配置。 |
| 10 | `create` 用于创建自定义插件。 |
| 11 | `platform` 用于从自定义创建的插件中添加或删除平台。 |

## 附加命令

如果您遇到困难，可以随时使用`plugman -help`命令。可以使用`plugman -v`检查版本。要搜索插件，您可以使用`plugman search`，最后可以使用`plugman config setregistry`命令更改插件注册表。

### 笔记

由于Cordova用于跨平台开发，因此在后续章节中我们将使用`Cordova CLI`而不是`Plugman`来安装插件。