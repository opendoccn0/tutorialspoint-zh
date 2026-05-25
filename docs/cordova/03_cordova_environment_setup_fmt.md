# 科尔多瓦 - 环境设置

在本章中，我们将了解 Cordova 的环境设置。首先，我们需要安装一些组件。下表列出了这些组件。

| 序列号 | 软件及说明 |
| :--- | :--- |
| 1 | **NodeJS 和 NPM** NodeJS 是 Cordova 开发所需的平台。查看我们的 [`/nodejs/nodejs_environment_setup.htm`](/nodejs/nodejs_environment_setup.htm) 以了解更多详细信息。 |
| 2 | **安卓软件开发工具包** 对于Android平台，您需要在您的机器上安装Android SDK。查看 [`/android/android_environment_setup.htm`](/android/android_environment_setup.htm) 以了解更多详细信息。 |
| 3 | **代码** 对于 iOS 平台，您需要在计算机上安装 xCode。查看 [`/ios/ios_environment_setup.htm`](/ios/ios_environment_setup.htm) 以了解更多详细信息。 |

## 安装科尔多瓦

在开始之前，您需要知道我们将在教程中使用 Windows `命令提示符`。

### 第 1 步 - 安装 git

即使您不使用 `git`，也应该安装它，因为 Cordova 将其用于某些后台进程。你可以[在这里](https://git-scm.com/downloads)下载 `git`。安装 `git` 后，打开环境变量。

*   右键单击计算机
*   特性
*   高级系统设置
*   环境变量
*   系统变量
*   编辑

**将以下内容复制到变量值字段**的末尾。这是 `git` 安装的默认路径。如果您将其安装在不同的路径上，则应该使用它而不是下面的示例代码。

```
;C:\Program Files (x86)\Git\bin;C:\Program Files (x86)\Git\cmd
```

现在您可以在命令提示符中输入 `git` 来测试安装是否成功。

### 第 2 步 - 安装 Cordova

此步骤将全局下载并安装 Cordova 模块。打开命令提示符并运行以下命令：

```
C:\Users\username>npm install -g cordova
```

您可以通过运行来检查已安装的版本：

```
C:\Users\username>cordova -v
```

这是您开始在 Windows 操作系统上开发 Cordova 应用程序所需的一切。在下一个教程中，我们将向您展示如何创建第一个应用程序。