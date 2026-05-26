# Flutter - 安装

本章将详细指导您在本地计算机上安装 Flutter。

## 在 Windows 中安装

在本节中，让我们看看如何在 Windows 系统中安装 Flutter SDK 及其要求。

### 步骤 1
转到 URL [https://flutter.dev/docs/get-started/install/windows](https://flutter.dev/docs/get-started/install/windows) 并下载最新的 Flutter SDK。截至2019年4月，版本为1.2.1，文件为 `flutter_windows_v1.2.1-stable.zip`。

### 步骤 2
将 zip 存档解压到文件夹中，例如 `C:\flutter\`。

### 步骤 3
更新系统路径以包含 `flutter bin` 目录。

### 步骤 4
Flutter 提供了一个工具 `flutter doctor` 来检查是否满足 flutter 开发的所有要求。

```bash
flutter doctor
```

### 步骤 5
运行上述命令将分析系统并显示其报告，如下所示：

```shell
Doctor summary (to see all details, run flutter doctor -v):
[√] Flutter (Channel stable, v1.2.1, on Microsoft Windows [Version
10.0.17134.706], locale en-US)
[√] Android toolchain - develop for Android devices (Android SDK version
28.0.3)
[√] Android Studio (version 3.2)
[√] VS Code, 64-bit edition (version 1.29.1)
[!] Connected device
! No devices available
! Doctor found issues in 1 category.
```

报告称，所有开发工具均可用，但设备未连接。我们可以通过 USB 连接 Android 设备或启动 Android 模拟器来解决此问题。

### 步骤 6
安装最新的 Android SDK（如果 `flutter doctor` 报告）。

### 步骤 7
安装最新的 Android Studio（如果 `flutter doctor` 报告）。

### 步骤 8
启动 Android 模拟器或将真实的 Android 设备连接到系统。

### 步骤 9
安装适用于 Android Studio 的 Flutter 和 Dart 插件。它提供了创建新 Flutter 应用程序的启动模板、在 Android studio 本身中运行和调试 Flutter 应用程序的选项等。

*   打开 Android Studio。
*   单击 文件 → 设置 → 插件。
*   选择 Flutter 插件并单击“安装”。
*   当提示安装 Dart 插件时，单击“是”。
*   重新启动 Android Studio。

## 在 MacOS 中安装

要在 MacOS 上安装 Flutter，您必须按照以下步骤操作：

### 步骤 1
转到 URL [https://flutter.dev/docs/get-started/install/macos](https://flutter.dev/docs/get-started/install/macos) 并下载最新的 Flutter SDK。截至 2019 年 4 月，版本为 1.2.1，文件为 `flutter_macos_v1.2.1-stable.zip`。

### 步骤 2
将 zip 存档解压到文件夹中，例如 `/path/to/flutter`。

### 步骤 3
更新系统路径以包含 `flutter bin` 目录（在 `~/.bashrc` 文件中）。

```bash
export PATH="$PATH:/path/to/flutter/bin"
```

### 步骤 4
使用以下命令在当前会话中启用更新的路径，然后也进行验证。

```bash
source ~/.bashrc
source $HOME/.bash_profile
echo $PATH
```

Flutter 提供了一个工具 `flutter doctor` 来检查是否满足 flutter 开发的所有要求。它与 Windows 的对应部分类似。

### 步骤 5
安装最新的 XCode（如果 `flutter doctor` 报告）。

### 步骤 6
安装最新的 Android SDK（如果 `flutter doctor` 报告）。

### 步骤 7
安装最新的 Android Studio（如果 `flutter doctor` 报告）。

### 步骤 8
启动 Android 模拟器或将真实的 Android 设备连接到系统来开发 Android 应用程序。

### 步骤 9
打开 iOS 模拟器或将真实的 iPhone 设备连接到系统来开发 iOS 应用程序。

### 步骤 10
安装适用于 Android Studio 的 Flutter 和 Dart 插件。它提供了创建新 Flutter 应用程序的启动模板、在 Android studio 本身中运行和调试 Flutter 应用程序的选项等。

*   打开 Android Studio。
*   单击 首选项 → 插件。
*   选择 Flutter 插件并点击安装。
*   当提示安装 Dart 插件时，单击“是”。
*   重新启动 Android Studio。