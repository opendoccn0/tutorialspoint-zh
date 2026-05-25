# Meteor - 在移动设备上运行

* * *

在本章中，我们将学习如何在 Android 设备上运行该应用程序。Meteor 最近刚刚为 Windows 操作系统添加了此功能，因此我们需要将 Meteor 应用程序更新到 1.3 beta 版本。

**注意**- 在撰写本教程时，Meteor 1.3 版本处于 Beta 阶段。一旦生产版本发布，我们将对此进行更新。

由于我们想使用最新的 Meteor 版本，因此可以通过在命令提示符窗口中运行以下代码来更新它。

```
C:\Users\username\Desktop\meteorApp>meteor update --release 1.3-beta.11

```

## 第 1 步 - 安装 Android SDK

使用下表中的链接安装 Android SDK。

| 先生。 | 软件及说明 |
| 1 | **Java开发套件和Android SDK**您将需要 Android SDK 才能在移动环境上运行 Meteor 应用程序。如果您尚未安装，可以查看我们的[Android 环境设置](/android/android_environment_setup.htm)教程。 |

## 第 2 步 - 添加 Android 平台

现在，我们需要将 Android 平台添加到我们的项目中。

```
C:\Users\username\Desktop\meteorApp>meteor add-platform android

```

## 第 3 步 - 在 Android 模拟器上运行应用程序

要在 Android 模拟器上运行应用程序，我们将在行末尾使用**–verbose命令，以便能够识别启动过程中可能出现的错误。**

```
C:\Users\username\Desktop\meteorApp>meteor run android --verbose

```

![流星手机](img/9fc5ddf5b55d05a65e851b12df212d08.png)

## 在 Android 设备上运行应用程序

由于 Android 模拟器速度很慢，因此直接在设备上运行应用程序始终是更好的选择。您可以通过将设备连接到计算机，启用开发人员模式和 USB 调试来完成此操作。

对于特定设备，此过程有所不同。您需要在**“设置/关于”**中找到**“内部版本号”**，然后点击七次。您将收到一条通知，表明您是开发人员，并且**开发人员选项**将被解锁。

 ****再次搜索您的**设置**并启用**USB 调试**。

您可以在命令提示符中使用以下命令在移动设备上运行 Meteor 应用程序。

```
C:\Users\username\Desktop\meteorApp>meteor run android-device

```****