# React Native - 环境设置

您需要安装一些东西来设置 React Native 的环境。我们将使用 OSX 作为我们的构建平台。

| 序号 | 软件 | 描述 |
| --- | --- | --- |
| 1 | `NodeJS` 和 `NPM` | 您可以按照我们的 [NodeJS 环境设置](/nodejs/nodejs_environment_setup.htm) 教程来安装 `NodeJS`。 |

## 第1步：安装 `create-react-native-app`

在系统中成功安装 `NodeJS` 和 `NPM` 后，您可以继续安装 `create-react-native-app` （全局如下所示）。

```
C:\Users\Tutorialspoint> npm install -g create-react-native-app
```

## 第2步：创建项目

浏览所需的文件夹并创建一个新的 React Native 项目，如下所示。

```
C:\Users\Tutorialspoint>cd Desktop
C:\Users\Tutorialspoint\Desktop>create-react-native-app MyReactNative
```

执行上述命令后，将创建一个具有指定名称的文件夹，其中包含以下内容。

![环境项目](img/50a250eab3fb869b83f2b078755ba268.png)

## 第3步：`NodeJS` `Python` `Jdk8`

确保系统中安装了 `Python`、`NodeJS` 和 `jdk8`，如果没有，请安装它们。除此之外，建议安装最新版本的 `yarn` 以避免某些问题。

## 第4步：安装 React Native CLI

您可以使用 `npm install -g react-native-cli` 命令在 `npm` 上安装 React Native 命令行界面，如下所示。

```
npm install -g react-native-cli
```

![环境命令行](img/7093c494fec4c3a215cb53874f0b6620.png)

## 第5步：启动 React Native

要验证安装，请浏览项目文件夹并尝试使用启动命令启动项目。

```
C:\Users\Tutorialspoint\Desktop>cd MyReactNative
C:\Users\Tutorialspoint\Desktop\MyReactNative>npm start
```

如果一切顺利，您将获得如下所示的二维码。

![环境包安装程序](img/b3ec804ffcf2d31b6420b3d95e0c4218.png)

按照说明，在 Android 设备上运行 React Native 应用程序的一种方法是使用 `expo`。在您的Android设备中安装 `expo` 客户端并扫描上面获得的二维码。

## 第6步：弹出项目

如果您想使用 `android studio` 运行 `android` 模拟器，请按 `ctrl+c` 退出当前命令行。

然后，执行运行 `npm run eject` 命令。

```
npm run eject
```

这会提示您选择弹出选项，使用箭头选择第一个选项，然后按 `Enter` 键。

![环境弹出命令](img/b5d10387713b52fa07fd4df1a6dcef9b.png)

然后，您应该建议主屏幕上的应用程序名称以及 `Android studio` 和 `Xcode` 项目的项目名称。

![环境弹出命令问题](img/c1c23a4c21d0960de02c5d852cfe71fe.png)

尽管您的项目已成功弹出，但您可能会收到如下错误 -

![环境弹出错误](img/29861d8c53c64ee4a275bb32e9e06a08.png)

忽略此错误并使用以下命令为 `android` 运行 React Native -

```
react-native run-android
```

但是，在此之前你需要安装 `android studio`。

## 第7步：安装 Android Studio

访问网页 [https://developer.android.com/studio/](https://developer.android.com/studio/) 并下载 `android studio`。

![环境 Android Studio](img/67bcb793ca69948c9e4a2e981e8d9abd.png)

下载它的安装文件后，双击它并继续安装。

![环境 Android Studio3](img/4746dc0816d5806cdd355d5d69744fdf.png)

## 步骤8：配置 AVD 管理器

要配置 `AVD` 管理器，请单击菜单栏中的相应图标。

![配置 AVD 管理器](img/f0c18d271a13540a27f82a0cfb3442d1.png)

## 步骤9：配置 AVD 管理器

选择设备定义，建议使用 `Nexus 5X`。

![选择设备定义](img/776a9d2d2bdd9557fac8b30b478c0373.png)

单击“下一步”按钮，您将看到“系统映像”窗口。选择 `x86` 图像选项卡。

![系统镜像](img/57bc77d58c3a9f825c8fd8fc47167635.png)

然后，选择棉花糖并单击下一步。

![选择系统镜像](img/c652edf536b73222bde1a0cb9364ad29.png)

最后点击 `Finish` 按钮完成 `AVD` 配置。

![验证配置](img/ed24daa592cfe249ef0c25f08a80b86b.png)

配置虚拟设备后，单击操作列下的播放按钮来启动 `Android` 模拟器。

![您的虚拟设备](img/cfb398f4180e2a4cfb9f15abd9e509b2.png)

## 第10步：运行 `android`

打开命令提示符，浏览项目文件夹，然后执行 `react-native run-android` 命令。

![运行安卓](img/3640ed83be6155fadf90677a7fde8999.png)

然后，您的应用程序在另一个提示中开始执行，您可以看到其状态。

![执行状态](img/6a2556ded7f1bad9bfc16f127457c6fa.png)

在您的 `Android` 模拟器中，您可以看到默认应用程序的执行情况为 -

![React Native 默认应用程序](img/f65f09d40c3517939962aded1776bc3a.png)

## 第11步：`local.properties`

打开项目文件夹 `SampleReactNative/android` 中的 `android` 文件夹（在本例中）。创建名为 `local.properties` 的文件并在其中添加以下路径。

```
sdk.dir = /C:\\Users\\Tutorialspoint\\AppData\\Local\\Android\\Sdk
```

在这里，将 `Tutorialspoint` 替换为您的用户名。

## 第12步：热重载

要构建应用程序，请修改 `App.js`，所做的更改将在 `Android` 模拟器上自动更新。

如果没有，请单击 `android` 模拟器，然后按 `ctrl+m`，选择“启用热重载”选项。

![环境热重载](img/e27f31a693d7705166f8656e48f5cd3a.png)