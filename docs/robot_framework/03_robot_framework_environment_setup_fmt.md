# 机器人框架 - 环境设置

机器人框架是使用`Python`构建的。在本章中，我们将学习如何设置 `Robot Framework`。要使用机器人框架，我们需要安装以下内容 -
*   `Python`
*   `点`
*   `机器人框架`
*   用于 `Ride IDE` 的 `wxPython`
*   `机器人框架骑行`

## 安装Python

要安装 `python`，请访问 `python` 官方网站 - [https://www.python.org/downloads/](https://www.python.org/downloads/)并根据您的操作系统（`Windows`、`Linux/Unix`、`Mac` 和 `OS X`）下载最新版本或之前版本的 `python` ）你将要使用。

这是 `python` 下载站点的屏幕截图 -

![安装Python](img/8fa5390f9214865d1ef5798b7da39293.png)

根据发布日期提供的最新版本如下 -

![发布日期](img/7a9801f543f261b36a00e3496e2d2faa.png)

在下载 `python` 之前，建议您通过在命令行中运行以下命令来检查您的系统是否已存在 `python` -

### Windows安装

```
python --version
```

![Windows安装](img/b1844261dba937d92f00f388b9a93e0e.png)

如果我们得到 `python` 的版本作为输出，那么我们的系统中已经安装了 `python`。否则，您将看到如上所示的显示。

在这里，我们将下载 `python 2.7` 版本，因为它与我们现在使用的 `Windows 8` 兼容。下载后，双击 `.exe` `python` download 在您的系统上安装 `python`。按照安装步骤在您的系统上安装 `Python`。安装后，为了使 `python` 全局可用，我们需要将路径添加到 `Windows` 中的环境变量中，如下所示 -

## 设置 Windows 的路径

右键单击我的电脑图标并选择属性。单击高级系统设置，将显示以下屏幕。

![设置路径 Windows](img/f634113dfbc4ece687424d8581cbc5e7.png)

单击上面突出显示的`环境变量`按钮，它将向您显示如下屏幕 -

![环境变量](img/7e1ff6839251c68715a66124800356db.png)

选择`变量路径`并单击`编辑`按钮。

![可变路径](img/e434d911bc90091536af16b267c7cbad.png)

获取`python`的安装路径并将其添加到最后的变量值中，如上所示。

完成此操作后，您可以检查 `python` 是否从任何路径或目录安装，如下所示 -

![变量值](img/1d30659458faa2faa06d9e347145e9f1.png)