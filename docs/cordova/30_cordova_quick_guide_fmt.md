# 科尔多瓦 - 快速指南

# 科尔多瓦 - 概述

`Cordova`是一个使用 HTML、CSS 和 JavaScript 构建混合移动应用程序的平台。

官方文档为我们提供了 Cordova 的定义 -

> “Apache Cordova 是一个开源移动开发框架。它允许您使用标准 Web 技术（例如 HTML5、CSS3 和 JavaScript）进行跨平台开发，避免每种移动平台本机开发语言。应用程序在针对每个平台的包装器中执行，并且依靠符合标准的 API 绑定来访问每个设备的传感器、数据和网络状态。”

## 科尔多瓦特点

现在让我们简单了解一下Cordova的特点。

### 命令行界面 (`Cordova CLI`)

该工具可用于启动项目、为不同平台构建流程、安装插件以及许多其他有用的东西，使开发过程变得更容易。您将在后续章节中学习如何使用命令行界面。

### `Cordova` 核心组件

`Cordova` 提供了一组每个移动应用程序都需要的核心组件。这些组件将用于创建应用程序的基础，因此我们可以花更多的时间来实现我们自己的逻辑。

### 科尔多瓦插件

`Cordova` 提供的 API 将用于为我们的 JavaScript 应用程序实现本机移动功能。

### 执照

`Cordova` 根据 Apache 许可证 2.0 版获得许可。Apache 和 Apache 羽毛徽标是 Apache 软件基金会的商标。

## 科尔多瓦的优势

现在我们将讨论 `Cordova` 的优点。

*   `Cordova` 提供了一个用于构建混合移动应用程序的平台，因此我们可以开发一款可在不同移动平台（IOS、Android、Windows Phone、Amazon-fireos、blackberry、Firefox OS、Ubuntu 和 tizien）上使用的应用程序。
*   开发混合应用程序比开发本机应用程序更快，因此 `Cordova` 可以节省开发时间。
*   由于我们在使用 `Cordova` 时使用 JavaScript，因此不需要学习特定于平台的编程语言。
*   有许多社区附加组件可以与 `Cordova` 一起使用，它们有几个库和框架，它们针对与 `Cordova` 的使用进行了优化。

## 科尔多瓦的局限性

以下是科尔多瓦的局限性。

*   混合应用程序比本机应用程序慢，因此对于需要大量数据和功能的大型应用程序来说，使用 `Cordova` 并不是最佳选择。
*   跨浏览器兼容性可能会产生很多问题。大多数时候，我们正在为不同平台构建应用程序，因此测试和优化可能非常耗时，因为我们需要覆盖大量设备和操作系统。
*   某些插件与不同设备和平台存在兼容性问题。还有一些 `Cordova` 尚不支持的本机 API。

# 科尔多瓦 - 环境设置

在本章中，我们将了解 `Cordova` 的环境设置。首先，我们需要安装一些组件。下表列出了这些组件。

| 序列号 | 软件及说明 |
| :--- | :--- |
| 1 | **`NodeJS` 和 `NPM`**<br>`NodeJS` 是 `Cordova` 开发所需的平台。查看我们的[NodeJS 环境设置](/nodejs/nodejs_environment_setup.htm)以了解更多详细信息。 |
| 2 | **安卓软件开发工具包**<br>对于Android平台，您需要在您的机器上安装 `Android SDK`。查看[Android 环境设置](/android/android_environment_setup.htm)以了解更多详细信息。 |
| 3 | **代码**<br>对于 iOS 平台，您需要在计算机上安装 `xCode`。查看[iOS 环境设置](/ios/ios_environment_setup.htm)以了解更多详细信息。 |

## 安装科尔多瓦

在开始之前，您需要知道我们将在教程中使用 Windows**命令提示符。**

### 第 1 步 - 安装 `git`

即使您不使用 `git`，也应该安装它，因为 `Cordova` 将其用于某些后台进程。你可以[在这里](https://git-scm.com/downloads)下载 `git`。安装 `git` 后，打开环境变量。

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

现在您可以在命令提示符中输入**`git`**来测试安装是否成功。

### 第 2 步 - 安装 `Cordova`

此步骤将全局下载并安装 `Cordova` 模块。打开命令提示符并运行以下命令 -

```
C:\Users\username>npm install -g cordova
```

您可以通过运行来检查已安装的版本 -

```
C:\Users\username>cordova -v
```

这是您开始在 Windows 操作系统上开发 `Cordova` 应用程序所需的一切。在下一个教程中，我们将向您展示如何创建第一个应用程序。

# 科尔多瓦 - 第一次申请

我们已经了解了如何安装 `Cordova` 并为其设置环境。一旦一切准备就绪，我们就可以创建我们的第一个混合 `Cordova` 应用程序。

## 第 1 步 - 创建应用程序

在命令提示符中打开要安装应用程序的目录。我们将在桌面上创建它。

```
C:\Users\username\Desktop>cordova create CordovaProject io.cordova.hellocordova CordovaApp
```

*   **`CordovaProject`**是创建应用程序的目录名称。
*   **`io.cordova.hellocordova`**是默认的反向域值。如果可能的话，您应该使用自己的域值。
*   **`CordovaApp`**是您的应用程序的标题。

## 第 2 步 - 添加平台

您需要在命令提示符中打开项目目录。在我们的示例中，它是**`CordovaProject`**。您应该只选择您需要的平台。为了能够使用指定平台，您需要安装特定平台的SDK。由于我们是在windows上开发，所以可以使用以下平台。我们已经安装了 `Android SDK`，因此本教程仅安装 `android` 平台。

```
C:\Users\username\Desktop\CordovaProject>cordova platform add android
```

还有其他可以在 Windows 操作系统上使用的平台。

```
C:\Users\username\Desktop\CordovaProject>cordova platform add wp8
```

```
C:\Users\username\Desktop\CordovaProject>cordova platform add amazon-fireos
```

```
C:\Users\username\Desktop\CordovaProject>cordova platform add windows
```

```
C:\Users\username\Desktop\CordovaProject>cordova platform add blackberry10
```

```
C:\Users\username\Desktop\CordovaProject>cordova platform add firefoxos
```

如果您在 Mac 上开发，您可以使用 -

```
$ cordova platform add IOS
```

```
$ cordova platform add amazon-fireos
```

```
$ cordova platform add android
```

```
$ cordova platform add blackberry10
```

```
$ cordova platform add firefoxos
```

您还可以使用以下命令从项目中删除平台 -

```
C:\Users\username\Desktop\CordovaProject>cordova platform rm android
```

## 第 3 步 - 构建和运行

在此步骤中，我们将为指定平台构建应用程序，以便我们可以在移动设备或模拟器上运行它。

```
C:\Users\username\Desktop\CordovaProject>cordova build android
```

现在我们可以运行我们的应用程序了。如果您使用默认模拟器，您应该使用 -

```
C:\Users\username\Desktop\CordovaProject>cordova emulate android
```

如果您想使用外部模拟器或真实设备，您应该使用 -

```
C:\Users\username\Desktop\CordovaProject>cordova run android
```

**注意**- 我们将使用**`Genymotion android 模拟器`**，因为它比默认模拟器更快、响应更灵敏。[您可以在这里](https://www.genymotion.com/#!/store)找到模拟器。您还可以通过从选项中启用**USB 调试并通过 USB 电缆将其连接到计算机来使用真实设备进行测试。**对于某些设备，您还需要安装 USB 驱动程序。

一旦我们运行该应用程序，它就会将其安装在我们指定的平台上。如果一切都完成且没有错误，输出应显示应用程序的默认启动屏幕。

![科尔多瓦应用程序](img/269a6eb0d8ba504f6b5c1612e8de0a9a.png)

在下一个教程中，我们将向您展示如何配置 `Cordova` 应用程序。

# `Cordova` - `config.xml` 文件

`config.xml`文件是我们可以更改应用程序配置**的**地方。当我们在上一个教程中创建应用程序时，我们设置了反向域名和名称。**可以在`config.xml`**文件中更改这些值。当我们创建应用程序时，默认的配置文件也会被创建。

![配置 XML 默认值](img/e44ff7fd719bd4386cd6352bde9fe1e1.png)

下表解释了**`config.xml`**中的配置元素。

## `config.xml` 配置表

| 序列号 | 元素与细节 |
| :--- | :--- |
| 1 | **`小部件`**<br>我们在创建应用程序时指定的应用程序反向域值。 |
| 2 | **`姓名`**<br>我们在创建应用程序时指定的应用程序名称。 |
| 3 | **`描述`**<br>该应用程序的说明。 |
| 4 | **`作者`**<br>该应用程序的作者。 |
| 5 | **`内容`**<br>应用程序的起始页面。它位于**`www`**目录内。 |
| 6 | **`插入`**<br>当前安装的插件。 |
| 7 | **`使用权`**<br>用于控制对外部域的访问。默认**`原始`**值设置为 *，这意味着允许访问任何域。该值将不允许打开某些特定的 URL 以保护信息。 |
| 8 | **`允许意图`**<br>允许特定 URL 要求应用程序打开。例如，**`<allow-intent href = "tel:*" />`**将允许 `tel:` 链接打开拨号器。 |
| 9 | **`平台`**<br>用于构建应用程序的平台。 |

# 科尔多瓦 - 存储

我们可以使用可用于在客户端应用程序上存储数据的存储 API。这将有助于用户离线时应用程序的使用，并且还可以提高性能。由于本教程是针对初学者的，因此我们将向您展示如何使用**`本地存储`**。在我们后续的教程之一中，我们将向您展示可以使用的其他插件。

## 第 1 步 - 添加按钮

**我们将在`index.html`**文件中创建四个按钮。这些按钮将位于**`div class = "app"`**元素内。

```
<button id = "setLocalStorage">SET LOCAL STORAGE</button>
<button id = "showLocalStorage">SHOW LOCAL STORAGE</button>
<button id = "removeProjectFromLocalStorage">REMOVE PROJECT</button>
<button id = "getLocalStorageByKey">GET BY KEY</button>
```

它将产生以下屏幕 -

![本地存储按钮](img/83aa846bee5b2031d7604fff755d94aa.png)

## 第 2 步 - 添加事件监听器

`Cordova` 安全策略不允许内联事件，因此我们将在 `index.js` 文件中添加事件侦听器。我们还将把**`window.localStorage`**分配给稍后将使用的**`localStorage`**变量。

```
document.getElementById("setLocalStorage").addEventListener("click", setLocalStorage);
document.getElementById("showLocalStorage").addEventListener("click", showLocalStorage);
document.getElementById("removeProjectFromLocalStorage").addEventListener
   ("click", removeProjectFromLocalStorage);
document.getElementById("getLocalStorageByKey").addEventListener
   ("click", getLocalStorageByKey);
var localStorage = window.localStorage;
```

## 第 3 步 - 创建函数

现在我们需要创建点击按钮时将调用的函数。第一个函数用于将数据添加到本地存储。

```
function setLocalStorage() {
   localStorage.setItem("Name", "John");
   localStorage.setItem("Job", "Developer");
   localStorage.setItem("Project", "Cordova Project");
}
```

下一个将记录我们添加到控制台的数据。

```
function showLocalStorage() {
   console.log(localStorage.getItem("Name"));
   console.log(localStorage.getItem("Job"));
   console.log(localStorage.getItem("Project"));
}
```

如果我们点击**“设置本地存储”**按钮，我们将把三个项目设置为本地存储。如果我们随后点击**显示本地存储**，控制台将记录我们想要的项目。

![本地存储日志](img/7b15363d17f6287e40dbb4bf347814e6.png)

现在让我们创建将从本地存储中删除项目的函数。

```
function removeProjectFromLocalStorage() {
   localStorage.removeItem("Project");
}
```

如果我们在删除项目后单击**“显示本地存储”**按钮，则输出将显示项目字段的**空值。**

![显示本地存储2](img/a76e0df2d7a5b9bd96594637e00cf360.png)

我们还可以使用**`key()`**方法获取本地存储元素，该方法将索引作为参数并返回具有相应索引值的元素。

```
function getLocalStorageByKey() {
   console.log(localStorage.key(0));
}
```

现在，当我们点击**GET BY KEY**按钮时，将显示以下输出。

![显示本地存储密钥](img/bec4394d68338f72a92db5c4e896a2e0.png)

### 笔记

当我们使用**`key()`**方法时，即使我们传递了参数**`0`**来检索第一个对象，控制台也会记录作业**而**不是**名称。**这是因为本地存储按字母顺序存储数据。

下表显示了所有可用的本地存储方法。

| 序列号 | 方法与细节 |
| :--- | :--- |
| 1 | **`设置项目（键，值）`**<br>用于将项目设置到本地存储。 |
| 2 | **`获取项目（键）`**<br>用于从本地存储获取项目。 |
| 3 | **`删除项目（键）`**<br>用于从本地存储中删除项目。 |
| 4 | **`键（索引）`**<br>用于通过使用本地存储中项目的**`索引`**来获取项目。这有助于按字母顺序对项目进行排序。 |
| 5 | **`长度（）`**<br>用于检索本地存储中存在的项目数。 |
| 6 | **`清除（）`**<br>用于从本地存储中删除所有键/值对。 |

# 科尔多瓦 - 活动

`Cordova` 项目中可以使用多种事件。下表显示了可用的事件。

| 序列号 | 活动及详情 |
| :--- | :--- |
| 1 | **`设备就绪`**<br>一旦 `Cordova` 完全加载，就会触发此事件。这有助于确保在加载所有内容之前不会调用 `Cordova` 函数。 |
| 2 | **`暂停`**<br>当应用程序进入后台时会触发此事件。 |
| 3 | **`恢复`**<br>当应用程序从后台返回时会触发此事件。 |
| 4 | **`返回键`**<br>当按下后退按钮时会触发此事件。 |
| 5 | **`菜单按钮`**<br>当按下菜单按钮时会触发此事件。 |
| 6 | **`搜索按钮`**<br>当按下 Android 搜索按钮时会触发此事件。 |
| 7 | **`开始呼叫按钮`**<br>当按下开始通话按钮时会触发此事件。 |
| 8 | **`结束通话按钮`**<br>当按下结束通话按钮时会触发此事件。 |
| 9 | **`音量减小按钮`**<br>当按下音量减小按钮时会触发此事件。 |
| 10 | **`音量增大按钮`**<br>当按下音量增大按钮时会触发此事件。 |

## 使用事件

所有事件的使用方式几乎相同。我们应该始终在`js`中添加事件侦听器，而不是内联事件调用，因为`Cordova 内容安全策略`不允许内联 Javascript。如果我们尝试内联调用事件，将显示以下错误。

![事件错误](img/48a0584c9e4c7b81f2510f4c35b4c525.png)

处理事件的正确方法是使用`addEventListener`。我们将通过示例了解如何使用`volumeupbutton`事件。

```
document.addEventListener("volumeupbutton", callbackFunction, false);  
function callbackFunction() { 
   alert('Volume Up Button is pressed!');
}
```

一旦我们按下音量增大按钮，屏幕就会显示以下警报。

![活动音量调高](img/2679010feb7922c1646f7c4e0f44d68a.png)

## 处理后退按钮

我们应该使用 Android 后退按钮来实现应用程序功能，例如返回上一屏幕。要实现您自己的功能，我们应该首先禁用用于退出应用程序的后退按钮。

```
document.addEventListener("backbutton", onBackKeyDown, false);  
function onBackKeyDown(e) { 
   e.preventDefault(); 
   alert('Back Button is Pressed!'); 
}
```

现在，当我们按下原生 Android 后退按钮时，警报将出现在屏幕上，而不是退出应用程序。这是通过使用`e.preventDefault()`命令来完成的。

![事件后退按钮](img/35145cd3b54ee26083d1d95fa565fc71.png)

## 科尔多瓦 - 后退按钮

### 处理后退按钮

您通常需要使用 Android 后退按钮来实现某些应用程序功能，例如返回上一屏幕。为了能够实现您自己的功能，您首先需要禁止在按下后退按钮时退出应用程序。

```
document.addEventListener("backbutton", onBackKeyDown, false);  
function onBackKeyDown(e) { 
   e.preventDefault(); 
   alert('Back Button is Pressed!'); 
}
```

现在，当我们按下原生 Android 后退按钮时，警报将出现在屏幕上，而不是退出应用程序。这是通过使用`e.preventDefault()`来完成的。

![事件后退按钮](img/35145cd3b54ee26083d1d95fa565fc71.png)

## 科尔多瓦 - 普拉格曼

Cordova Plugman 是一个有用的命令行工具，用于安装和管理插件。如果您的应用程序需要在某一特定平台上运行，您应该使用`plugman`。如果你想创建一个跨平台应用程序，你应该使用`cordova-cli`，它将修改不同平台的插件。

### 第 1 步 - 安装 Plugman

打开命令提示符窗口并运行以下代码片段来安装`plugman`。

```
C:\Users\username\Desktop\CordovaProject>npm install -g plugman
```

### 第 2 步 - 安装插件

为了了解如何使用`plugman`安装Cordova插件，我们将以Camera插件为例。

```
C:\Users\username\Desktop\CordovaProject>plugman  
   install --platform android --project platforms\android  
   --plugin cordova-plugin-camera 
   plugman uninstall --platform android --project platforms\android  
   --plugin cordova-plugin-camera
```

我们需要考虑三个参数，如上所示。

*   `--platform` - 我们正在使用的平台（android、ios、amazon-fireos、wp8、blackberry10）。
*   `--project` - 构建项目的路径。在我们的例子中，它是`platforms\android`目录。
*   `--plugin` - 我们要安装的插件。

如果设置有效的参数，命令提示符窗口应显示以下输出。

![Plugman 安装 CMD 输出](img/0027ba52ea17dad5f93b63cad176921f.png)

### 附加方法

您可以使用类似的卸载方法。

```
C:\Users\username\Desktop\CordovaProject>plugman uninstall  
   --platform android --project platforms\android --plugin cordova-plugin-camera
```

命令提示符控制台将显示以下输出。

![Plugman 卸载 CMD 输出](img/b7ee6c66acd16d9fb21cda013d4a2430.png)

`Plugman` 提供了一些可以使用的附加方法。下表列出了这些方法。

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

### 附加命令

如果您遇到困难，可以随时使用`plugman -help`命令。可以使用`plugman -v`检查版本。要搜索插件，您可以使用`plugman search`，最后可以使用`plugman config setregistry`命令更改插件注册表。

### 笔记

由于Cordova用于跨平台开发，因此在后续章节中我们将使用`Cordova CLI`而不是`Plugman`来安装插件。

## Cordova - 电池状态

此 Cordova 插件用于监控设备的电池状态。该插件将监控设备电池发生的每一个变化。

### 第 1 步 - 安装电池插件

要安装此插件，我们需要打开命令提示符窗口并运行以下代码。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-battery-status
```

### 第 2 步 - 添加事件监听器

当你打开`index.js`文件时，你会发现`onDeviceReady`函数。这是应该添加事件侦听器的位置。

```
window.addEventListener("batterystatus", onBatteryStatus, false);
```

### 第 3 步 - 创建回调函数

我们将在`index.js`文件的底部创建`onBatteryStatus`回调函数。

```
function onBatteryStatus(info) { 
   alert("BATTERY STATUS:  Level: " + info.level + " isPlugged: " + info.isPlugged); 
}
```

当我们运行该应用程序时，将触发警报。此时，电池已充电 100%。

当状态改变时，将显示新的警报。电池状态显示电池现已充电 99%。

![电池状态变化](img/2820152bb7af9aeb0df20b836052b70c.png)

如果我们将设备插入充电器，新警报将显示`isPlugged`值更改为`true`。

![电池状态 已插入](img/baa47c71b0c8ca1be3bba9962cbe3b8e.png)

### 附加活动

除了`batterystatus`事件之外，该插件还提供两个附加事件。这些事件的使用方式与`batterystatus`事件相同。

| 序列号 | 活动及详情 |
| :--- | :--- |
| 1 | `batterylow` 当电池电量百分比达到低值时触发该事件。该值根据不同的设备而变化。 |
| 2 | `batterycritical` 当电池电量百分比达到临界值时触发该事件。该值根据不同的设备而变化。 |

## 科尔多瓦 - 相机

该插件用于拍照或使用图片库中的文件。

### 第 1 步 - 安装相机插件

在命令提示符窗口中运行以下代码来安装此插件。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-camera
```

### 第 2 步 - 添加按钮和图像

现在，我们将创建用于调用相机的`button`和`img`，拍摄后将在其中显示图像。这将被添加到`div class = "app"`元素内的`index.html`中。

```
<button id = "cameraTakePicture">TAKE PICTURE</button>
<img id = "myImage"></img>
```

### 第 3 步 - 添加事件监听器

事件侦听器添加到`onDeviceReady`函数内，以确保 Cordova 在我们开始使用之前已加载。

```
document.getElementById("cameraTakePicture").addEventListener 
   ("click", cameraTakePicture);
```

### 步骤 4 - 添加功能（拍照）

我们将创建`cameraTakePicture`函数，该函数作为回调传递给我们的事件侦听器。当点击按钮时它将被触发。在此函数内，我们将调用插件 API 提供的`navigator.camera`全局对象。如果拍照成功，则将数据发送到`onSuccess`回调函数，如果拍照失败，则会显示带有错误消息的警报。我们将把这段代码放在`index.js`的底部。

```
function cameraTakePicture() { 
   navigator.camera.getPicture(onSuccess, onFail, {  
      quality: 50, 
      destinationType: Camera.DestinationType.DATA_URL 
   });  

   function onSuccess(imageData) { 
      var image = document.getElementById('myImage'); 
      image.src = "data:image/jpeg;base64," + imageData; 
   }  

   function onFail(message) { 
      alert('Failed because: ' + message); 
   } 
}
```

当我们运行应用程序并按下按钮时，本机相机将被触发。

![科尔多瓦相机拍照](img/6232c58ba75dcf511a2614c6450fa80a.png)

当我们拍摄并保存照片时，它会显示在屏幕上。

![Cordova 相机显示图像](img/10bf8e58d70be11b3de28c50a67c4036.png)

可以使用相同的过程从本地文件系统获取图像。唯一的区别是最后一步中创建的函数。可以看到添加了`sourceType`可选参数。

### 步骤1B

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-camera
```

### 步骤2B

```
<button id = "cameraGetPicture">GET PICTURE</button>
```

### 步骤3B

```
document.getElementById("cameraGetPicture").addEventListener("click", cameraGetPicture);
```

### 步骤4B

```
function cameraGetPicture() {
   navigator.camera.getPicture(onSuccess, onFail, { quality: 50,
      destinationType: Camera.DestinationType.DATA_URL,
      sourceType: Camera.PictureSourceType.PHOTOLIBRARY
   });

   function onSuccess(imageURL) {
      var image = document.getElementById('myImage');
      image.src = imageURL;
   }

   function onFail(message) {
      alert('Failed because: ' + message);
   }
}
```

当我们按下第二个按钮时，文件系统将打开而不是相机，因此我们可以选择要显示的图像。

![Cordova 相机文件系统](img/1252922d7435ccddacd4ce10e0d9b8a0.png)

该插件提供了许多用于定制的可选参数。

| 序列号 | 参数及详情 |
| :--- | :--- |
| 1 | `quality` 图像质量，范围为 0-100。默认值为 50。 |
| 2 | `destinationType` `DATA_URL` 或 `0` 返回 base64 编码的字符串。`FILE_URI` 或 `1` 返回图像文件 URI。`NATIVE_URI` 或 `2` 返回图像本机 URI。 |
| 3 | `sourceType` `PHOTOLIBRARY` 或 `0` 打开照片库。`CAMERA` 或 `1` 打开本机相机。`SAVEDPHOTOALBUM` 或 `2` 打开保存的相册。 |
| 4 | `allowEdit` 允许图像编辑。 |
| 5 | `encodingType` `JPEG` 或 `0` 返回 JPEG 编码图像。`PNG` 或 `1` 返回 PNG 编码的图像。 |
| 6 | `targetWidth` 图像缩放宽度（以像素为单位）。 |
| 7 | `targetHeight` 图像缩放高度（以像素为单位）。 |
| 8 | `mediaType` `PICTURE` 或 `0` 仅允许选择图片。`VIDEO` 或 `1` 仅允许选择视频。`ALLMEDIA` 或 `2` 允许选择所有媒体类型。 |
| 9 | `correctOrientation` 用于校正图像的方向。 |
| 10 | `saveToPhotoAlbum` 用于将图像保存到相册中。 |
| 11 | `popoverOptions` 用于在 IOS 上设置弹出窗口位置。 |
| 12 | `cameraDirection` `FRONT` 或 `0` 前置摄像头。`BACK` 或 `1` 后置摄像头。 |

## 科尔多瓦 - 联系方式

该插件用于访问设备的联系人数据库。在本教程中，我们将向您展示如何创建、查询和删除联系人。

### 第 1 步 - 安装联系人插件

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-contacts
```

### 第 2 步 - 添加按钮

该按钮将用于调用`createContact`函数。我们将其放置在`index.html`文件中的`div class = "app"`中。

```
<button id = "createContact">ADD CONTACT</button>
<button id = "findContact">FIND CONTACT</button>
<button id = "deleteContact">DELETE CONTACT</button>
```

### 第 3 步 - 添加事件监听器

打开`index.js`并将以下代码片段复制到`onDeviceReady`函数中。

```
document.getElementById("createContact").addEventListener("click", createContact);
document.getElementById("findContact").addEventListener("click", findContact);
document.getElementById("deleteContact").addEventListener("click", deleteContact);
```

## 步骤 3A - 回调函数 (`navigator.contacts.create`)

现在，我们的设备上没有存储任何联系人。

![科尔多瓦接触空](img/d12a617736cc0366ac69332a5cc9f447.png)

我们的第一个回调函数将调用`navigator.contacts.create`方法，我们可以在其中指定新的联系人数据。这将创建一个联系人并将其分配给`myContact`变量，但它不会存储在设备上。为了存储它，我们需要调用`save`方法并创建成功和错误回调函数。

```
function createContact() {
   var myContact = navigator.contacts.create({"displayName": "Test User"});
   myContact.save(contactSuccess, contactError);

   function contactSuccess() {
      alert("Contact is saved!");
   }

   function contactError(message) {
      alert('Failed because: ' + message);
   }

}
```

当我们点击**添加联系人**按钮时，新的联系人将被存储到设备联系人列表中。

![科尔多瓦 联系 创建](img/b3fbae9b6beebd245652cc104f04b7cf.png)

## 步骤 3B - 回调函数 (`navigator.contacts.find`)

我们的第二个回调函数将查询所有联系人。我们将使用`navigator.contacts.find`方法。`options`对象具有`filter`参数，用于指定搜索过滤器。使用`multiple = true`是因为我们想要从设备返回所有联系人。通过显示名称搜索联系人的字段键，因为我们在保存联系人时使用了它。

设置好选项后，我们就可以使用`find`方法来查询联系人了。对于找到的每个联系人，都会触发警报消息。

```
function findContacts() {
   var options = new ContactFindOptions();
   options.filter = "";
   options.multiple = true;
   fields = ["displayName"];
   navigator.contacts.find(fields, contactfindSuccess, contactfindError, options);

   function contactfindSuccess(contacts) {
      for (var i = 0; i < contacts.length; i++) {
         alert("Display Name = " + contacts[i].displayName);
      }
   }

   function contactfindError(message) {
      alert('Failed because: ' + message);
   }

}
```

当我们按下**“查找联系人”**按钮时，将触发一个警报弹出窗口，因为我们只保存了一个联系人。

![科尔多瓦联系人查找](img/3b0f4cefc2b9d4e1910cb75c56624734.png)

## 步骤 3C - 回调函数（删除）

在此步骤中，我们将再次使用`find`方法，但这次我们将设置不同的选项。`options.filter`设置为搜索必须删除的**测试用户**。在`contactfindSuccess`回调函数返回我们想要的联系人后，我们将使用需要自己的成功和错误回调的`remove`方法来删除它。

```
function deleteContact() {
   var options = new ContactFindOptions();
   options.filter = "Test User";
   options.multiple = false;
   fields = ["displayName"];
   navigator.contacts.find(fields, contactfindSuccess, contactfindError, options);

   function contactfindSuccess(contacts) {
      var contact = contacts[0];
      contact.remove(contactRemoveSuccess, contactRemoveError);

      function contactRemoveSuccess(contact) {
         alert("Contact Deleted");
      }

      function contactRemoveError(message) {
         alert('Failed because: ' + message);
      }
   }

   function contactfindError(message) {
      alert('Failed because: ' + message);
   }

}
```

现在，我们的设备上只存储了一个联系人。我们将手动再添加一个来向您展示删除过程。

![科尔多瓦联系多个](img/0e1f4bc872452ebab2b696e4a5f8386d.png)

现在，我们将单击**“删除联系人”**按钮来删除**测试用户**。如果我们再次检查联系人列表，我们将看到**测试用户**不再存在。

![科尔多瓦联系人已删除](img/91c1c4449d2e149e233cfcfc70f51429.png)

# 科尔多瓦 - 设备

该插件用于获取有关用户设备的信息。

## 第 1 步 - 安装设备插件

要安装此插件，我们需要在命令提示符中运行以下代码片段。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-device
```

## 第 2 步 - 添加按钮

我们将像使用其他 Cordova 插件一样使用此插件。让我们在`index.html`文件中添加一个按钮。该按钮将用于获取有关设备的信息。

```
<button id = "cordovaDevice">CORDOVA DEVICE</button>
```

## 第 3 步 - 添加事件监听器

Cordova 插件在`deviceready`事件之后可用，因此我们将事件侦听器放置在`index.js`的`onDeviceReady`函数内。

```
document.getElementById("cordovaDevice").addEventListener("click", cordovaDevice);
```

## 第 4 步 - 创建函数

以下函数将展示如何使用插件提供的所有可能性。我们将其放置在`index.js`中。

```
function cordovaDevice() {
   alert("Cordova version: " + device.cordova + "\n" +
      "Device model: " + device.model + "\n" +
      "Device platform: " + device.platform + "\n" +
      "Device UUID: " + device.uuid + "\n" +
      "Device version: " + device.version);
}
```

当我们单击**CORDOVA DEVICE**按钮时，警报将显示 Cordova 版本、设备型号、平台、UUID 和设备版本。

![Cordova 设备警报](img/0963aae4e498b0cd0f5c5efccdeb6f9c.png)

# Cordova - 加速度计

加速度计插件也称为`device-motion`。它用于在三个维度上跟踪设备运动。

## 第 1 步 - 安装加速度计插件

我们将使用`cordova-CLI`安装此插件。在命令提示符窗口中键入以下代码。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-device-motion
```

## 第 2 步 - 添加按钮

在此步骤中，我们将在`index.html`文件中添加两个按钮。一个用于获取当前加速度，另一个用于观察加速度变化。

```
<button id = "getAcceleration">GET ACCELERATION</button>
<button id = "watchAcceleration">WATCH ACCELERATION</button>
```

## 第 3 步 - 添加事件监听器

现在让我们将按钮的事件侦听器添加到`index.js`内的`onDeviceReady`函数。

```
document.getElementById("getAcceleration").addEventListener("click", getAcceleration);
document.getElementById("watchAcceleration").addEventListener(
   "click", watchAcceleration);
```

## 第 4 步 - 创建函数

现在，我们将创建两个函数。第一个函数将用于获取当前加速度，第二个函数将监视加速度，并且每三秒触发一次有关加速度的信息。我们还将添加由`setTimeout`函数包装的`clearWatch`函数，以在指定时间范围后停止监视加速。`frequency`参数用于每三秒触发一次回调函数。

```
function getAcceleration() {
   navigator.accelerometer.getCurrentAcceleration(
      accelerometerSuccess, accelerometerError);

   function accelerometerSuccess(acceleration) {
      alert('Acceleration X: ' + acceleration.x + '\n' +
         'Acceleration Y: ' + acceleration.y + '\n' +
         'Acceleration Z: ' + acceleration.z + '\n' +
         'Timestamp: '      + acceleration.timestamp + '\n');
   };

   function accelerometerError() {
      alert('onError!');
   };
}

function watchAcceleration() {
   var accelerometerOptions = {
      frequency: 3000
   }
   var watchID = navigator.accelerometer.watchAcceleration(
      accelerometerSuccess, accelerometerError, accelerometerOptions);

   function accelerometerSuccess(acceleration) {
      alert('Acceleration X: ' + acceleration.x + '\n' +
         'Acceleration Y: ' + acceleration.y + '\n' +
         'Acceleration Z: ' + acceleration.z + '\n' +
         'Timestamp: '      + acceleration.timestamp + '\n');

      setTimeout(function() {
         navigator.accelerometer.clearWatch(watchID);
      }, 10000);
   };

   function accelerometerError() {
      alert('onError!');
   };

}
```

现在，如果我们按下**“获取加速度”**按钮，我们将获得当前的加速度值。如果我们按下**手表加速**按钮，警报将每三秒触发一次。显示第三个警报后，将调用`clearWatch`函数，并且由于我们将超时设置为 10000 毫秒，因此我们不会再收到任何警报。

![科尔多瓦加速](img/6f6d70ff937b710665263936203581bb.png)

# Cordova - 设备方向

指南针用于显示相对于地理北基点的方向。

## 第 1 步 - 安装设备方向插件

打开命令提示符窗口并运行以下命令。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin
   add cordova-plugin-device-orientation
```

## 第 2 步 - 添加按钮

该插件类似于**加速**插件。现在让我们在`index.html`中创建两个按钮。

```
<button id = "getOrientation">GET ORIENTATION</button>
<button id = "watchOrientation">WATCH ORIENTATION</button>
```

## 第 3 步 - 添加事件监听器

现在，我们将在`index.js`的`onDeviceReady`函数内添加事件侦听器。

```
document.getElementById("getOrientation").addEventListener("click", getOrientation);
document.getElementById("watchOrientation").addEventListener("click", watchOrientation);
```

## 第 4 步 - 创建函数

我们将创建两个函数；第一个函数将生成当前加速度，另一个函数将检查方向变化。您可以看到我们再次使用`frequency`选项来监视每三秒发生的变化。

```
function getOrientation() {
   navigator.compass.getCurrentHeading(compassSuccess, compassError);

   function compassSuccess(heading) {
      alert('Heading: ' + heading.magneticHeading);
   };

   function compassError(error) {
      alert('CompassError: ' + error.code);
   };
}

function watchOrientation(){
   var compassOptions = {
      frequency: 3000
   }
   var watchID = navigator.compass.watchHeading(compassSuccess,
      compassError, compassOptions);

   function compassSuccess(heading) {
      alert('Heading: ' + heading.magneticHeading);

      setTimeout(function() {
         navigator.compass.clearWatch(watchID);
      }, 10000);
   };

   function compassError(error) {
      alert('CompassError: ' + error.code);
   };
}
```

由于指南针插件与加速插件几乎相同，因此这次我们将向您展示错误代码。有些设备没有指南针工作所需的磁传感器。如果您的设备没有它，将会显示以下错误。

![科尔多瓦指南针错误](img/138005e9db6f4f90804a3e14836b7856.png)

# 科尔多瓦 - 对话

Cordova 对话框插件将调用平台本机对话框 UI 元素。

## 第 1 步 - 安装对话框

在命令提示符窗口中键入以下命令来安装此插件。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-dialogs
```

## 第 2 步 - 添加按钮

现在让我们打开`index.html`并添加四个按钮，每个按钮对应一种类型的对话框。

```
<button id = "dialogAlert">ALERT</button>
<button id = "dialogConfirm">CONFIRM</button>
<button id = "dialogPrompt">PROMPT</button>
<button id = "dialogBeep">BEEP</button>
```

## 第 3 步 - 添加事件监听器

现在我们将在`index.js`的`onDeviceReady`函数中添加事件侦听器。一旦点击相应的按钮，监听器就会调用回调函数。

```
document.getElementById("dialogAlert").addEventListener("click", dialogAlert);
document.getElementById("dialogConfirm").addEventListener("click", dialogConfirm);
document.getElementById("dialogPrompt").addEventListener("click", dialogPrompt);
document.getElementById("dialogBeep").addEventListener("click", dialogBeep);
```

## 步骤 4A - 创建警报功能

由于我们添加了四个事件侦听器，因此我们现在将在`index.js`中为所有事件侦听器创建回调函数。第一个是`dialogAlert`。

```
function dialogAlert() {
   var message = "I am Alert Dialog!";
   var title = "ALERT";
   var buttonName = "Alert Button";
   navigator.notification.alert(message, alertCallback, title, buttonName);

   function alertCallback() {
      console.log("Alert is Dismissed!");
   }
}
```

如果我们单击警报按钮，我们将看到警报对话框。

![科尔多瓦警报对话框](img/7113a165fe14f931c3641ac4a1351e90.png)

当我们单击对话框按钮时，控制台上将显示以下输出。

![Cordova 警报对话框已关闭](img/49a45e8855c0ea3abfb885b086efa51a.png)

## 步骤 4B - 创建确认函数

我们需要创建的第二个函数是`dialogConfirm`函数。

```
function dialogConfirm() {
   var message = "Am I Confirm Dialog?";
   var title = "CONFIRM";
   var buttonLabels = "YES,NO";
   navigator.notification.confirm(message, confirmCallback, title, buttonLabels);

   function confirmCallback(buttonIndex) {
      console.log("You clicked " + buttonIndex + " button!");
   }
}
```

当按下确认按钮时，将弹出新对话框。

![Cordova 对话框确认](img/d944987264400e9631f94c7fa2de79fc.png)

我们将单击“是”按钮来回答问题。以下输出将显示在控制台上。

![Cordova 平台确认已被驳回](img/5b2c6248578ddf053e56b62c03a9d950.png)

## 步骤 4C - 创建提示函数

第三个函数是`dialogPrompt`函数。这允许用户在对话框输入元素中键入文本。

```
function dialogPrompt() {
   var message = "Am I Prompt Dialog?";
   var title = "PROMPT";
   var buttonLabels = ["YES","NO"];
   var defaultText = "Default"
   navigator.notification.prompt(message, promptCallback,
      title, buttonLabels, defaultText);

   function promptCallback(result) {
      console.log("You clicked " + result.buttonIndex + " button! \n" +
         "You entered " +  result.input1);
   }
}
```

PROMPT按钮将触发一个对话框，如下图所示。

![Cordova 对话框提示](img/a0116fd6b54a5556e76649a9bfc128d8.png)

在此对话框中，我们可以选择键入文本。我们将在控制台中记录此文本以及单击的按钮。

![Cordova 对话框提示已关闭](img/717491d8e7f9dfefca2352afade696a6.png)

## 步骤 4D - 创建蜂鸣功能

最后一个是`dialogBeep`函数。这用于调用音频蜂鸣通知。`times`参数将设置蜂鸣信号的重复次数。

```
function dialogBeep() {
   var times = 2;
   navigator.notification.beep(times);
}
```

当我们单击BEEP按钮时，我们会听到两次通知声，因为`times`值设置为`2`。

# 科尔多瓦 - 文件系统

该插件用于操作用户设备上的本机文件系统。

## 第 1 步 - 安装文件插件

我们需要在命令提示符下运行以下代码来安装此插件。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-file
```

## 第 2 步 - 添加按钮

在这个例子中，我们将向您展示如何创建文件、写入文件、读取文件和删除文件。因此，我们将在`index.html`中创建四个按钮。我们还将添加文本区域，其中将显示文件的内容。

```
<button id = "createFile">CREATE FILE</button>
<button id = "writeFile">WRITE FILE</button>
<button id = "readFile">READ FILE</button>
<button id = "removeFile">DELETE FILE</button>
<textarea id = "textarea"></textarea>
```

## 第 3 步 - 添加事件监听器

我们将在`onDeviceReady`函数内的`index.js`中添加事件侦听器，以确保在使用插件之前一切都已启动。

```
document.getElementById("createFile").addEventListener("click", createFile);
document.getElementById("writeFile").addEventListener("click", writeFile);
document.getElementById("readFile").addEventListener("click", readFile);
document.getElementById("removeFile").addEventListener("click", removeFile);
```

## 步骤 4A - 创建文件功能

该文件将在设备上的应用程序根文件夹中创建。为了能够访问根文件夹，您需要提供对文件夹的超级用户访问权限。在我们的例子中，根文件夹的路径是`\data\data\com.example.hello\cache`。目前该文件夹是空的。

![Cordova 文件根为空](img/1a89ee93f11ce5f24def3f47b3df1942.png)

现在让我们添加一个将创建`log.txt`文件的函数。我们将在`index.js`中编写此代码并向文件系统发送请求。此方法使用`window.TEMPORARY`或`window.PERSISTENT`。存储所需的大小以字节为单位（在我们的例子中为5MB）。

```
function createFile() {
   var type = window.TEMPORARY;
   var size = 5*1024*1024;
   window.requestFileSystem(type, size, successCallback, errorCallback)

   function successCallback(fs) {
      fs.root.getFile('log.txt', {create: true, exclusive: true}, function(fileEntry) {
         alert('File creation successfull!')
      }, errorCallback);
   }

   function errorCallback(error) {
      alert("ERROR: " + error.code)
   }
}
```

现在我们可以按“创建文件”按钮，警报将确认我们已成功创建文件。

![科尔多瓦文件创建](img/2d1ab5ada2b3843def6594a23448cbf7.png)

现在，我们可以再次检查我们的应用程序根文件夹，我们可以在那里找到我们的新文件。

![科尔多瓦文件根](img/3b26f9bae6cd1ac10ed5a21e46a15214.png)

## 步骤 4B - 写入文件功能

在此步骤中，我们将向文件写入一些文本。我们将再次向文件系统发送请求，然后创建文件写入器，以便能够写入我们分配给`blob`变量的Lorem Ipsum文本。

```
function writeFile() {
   var type = window.TEMPORARY;
   var size = 5*1024*1024;
   window.requestFileSystem(type, size, successCallback, errorCallback)

   function successCallback(fs) {
      fs.root.getFile('log.txt', {create: true}, function(fileEntry) {

         fileEntry.createWriter(function(fileWriter) {
            fileWriter.onwriteend = function(e) {
               alert('Write completed.');
            };

            fileWriter.onerror = function(e) {
               alert('Write failed: ' + e.toString());
            };

            var blob = new Blob(['Lorem Ipsum'], {type: 'text/plain'});
            fileWriter.write(blob);
         }, errorCallback);
      }, errorCallback);
   }

   function errorCallback(error) {
      alert("ERROR: " + error.code)
   }
}
```

按下“写入文件”按钮后，警报将通知我们写入成功，如下图所示。

![科尔多瓦文件写入](img/97fa04ce0261c27772ce989a5bfa7839.png)

现在我们可以打开`log.txt`，看到里面写着Lorem Ipsum。

![Cordova 文件根日志文本](img/de53d78d3592dda964b306cab2445667.png)

## 步骤 4C - 读取文件功能

在此步骤中，我们将读取`log.txt`文件并将其显示在`textarea`元素中。我们将向文件系统发送请求并获取文件对象，然后创建`reader`。当阅读器加载时，我们会将返回值分配给`textarea`。

```
function readFile() {
   var type = window.TEMPORARY;
   var size = 5*1024*1024;
   window.requestFileSystem(type, size, successCallback, errorCallback)

   function successCallback(fs) {
      fs.root.getFile('log.txt', {}, function(fileEntry) {

         fileEntry.file(function(file) {
            var reader = new FileReader();

            reader.onloadend = function(e) {
               var txtArea = document.getElementById('textarea');
               txtArea.value = this.result;
            };
            reader.readAsText(file);
         }, errorCallback);
      }, errorCallback);
   }

   function errorCallback(error) {
      alert("ERROR: " + error.code)
   }
}
```

当我们单击“读取文件”按钮时，文件中的文本将写入`textarea`内。

![科尔多瓦文件读取](img/0a8eeb0afcd0570bc56fcf9ff75e9d53.png)

## 步骤 4D - 删除文件功能

最后我们将创建删除`log.txt`文件的函数。

```
function removeFile() {
   var type = window.TEMPORARY;
   var size = 5*1024*1024;
   window.requestFileSystem(type, size, successCallback, errorCallback)

   function successCallback(fs) {
      fs.root.getFile('log.txt', {create: false}, function(fileEntry) {

         fileEntry.remove(function() {
            alert('File removed.');
         }, errorCallback);
      }, errorCallback);
   }

   function errorCallback(error) {
      alert("ERROR: " + error.code)
   }
}
```

现在，我们可以按“删除文件”按钮从应用程序根文件夹中删除该文件。该警报将通知我们删除操作成功。

![科尔多瓦文件删除](img/80a8d6c960254d426aa731a58cbaa2b1.png)

如果我们检查应用程序根文件夹，我们会发现它是空的。

![Cordova 文件根为空](img/1a89ee93f11ce5f24def3f47b3df1942.png)

# 科尔多瓦 - 文件传输

该插件用于上传和下载文件。

## 第 1 步 - 安装文件传输插件

我们需要打开命令提示符并运行以下命令来安装插件。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-file-transfer
```

## 第 2 步 - 创建按钮

在本章中，我们将向您展示如何上传和下载文件。让我们在`index.html`中创建两个按钮。

```
<button id = "uploadFile">UPLOAD</button>
<button id = "downloadFile">DOWNLOAD</button>
```

## 第 3 步 - 添加事件监听器

事件侦听器将在`onDeviceReady`函数内的`index.js`中创建。我们正在添加点击事件和回调函数。

```
document.getElementById("uploadFile").addEventListener("click", uploadFile);
document.getElementById("downloadFile").addEventListener("click", downloadFile);
```

## 步骤 4A - 下载功能

该函数用于将文件从服务器下载到设备。我们将文件上传到`postimage.org`以使事情变得更简单。您可能想使用自己的服务器。该函数放置在`index.js`中，当按下相应的按钮时就会触发。`uri`是服务器下载链接，`fileURI`是我们设备上 DCIM 文件夹的路径。

```
function downloadFile() {
   var fileTransfer = new FileTransfer();
   var uri = encodeURI("http://s14.postimg.org/i8qvaxyup/bitcoin1.jpg");
   var fileURL =  "///storage/emulated/0/DCIM/myFile";

   fileTransfer.download(
      uri, fileURL, function(entry) {
         console.log("download complete: " + entry.toURL());
      },

      function(error) {
         console.log("download error source " + error.source);
         console.log("download error target " + error.target);
         console.log("download error code" + error.code);
      },

      false, {
         headers: {
            "Authorization": "Basic dGVzdHVzZXJuYW1lOnRlc3RwYXNzd29yZA=="
         }
      }
   );
}
```

一旦我们按下`下载`按钮，文件就会从`postimg.org`服务器下载到我们的移动设备。我们可以检查指定的文件夹并看到`myFile`在那里。

![Cordova 文件传输下载](img/e086887d2316c0184ef00a2403f2eb42.png)

控制台输出将如下所示 -

![Cordova 文件传输下载日志](img/ecf698477ca351dcb1c24ed89761f6ac.png)

## 步骤 4B - 上传功能

现在让我们创建一个函数来获取文件并将其上传到服务器。同样，我们希望尽可能简化这一点，因此我们将使用`posttestserver.com`在线服务器进行测试。`uri`值将被链接以发布到`posttestserver`。

```
function uploadFile() {
   var fileURL = "///storage/emulated/0/DCIM/myFile"
   var uri = encodeURI("http://posttestserver.com/post.php");
   var options = new FileUploadOptions();
   options.fileKey = "file";
   options.fileName = fileURL.substr(fileURL.lastIndexOf('/')+1);
   options.mimeType = "text/plain";

   var headers = {'headerParam':'headerValue'};
   options.headers = headers;
   var ft = new FileTransfer();
   ft.upload(fileURL, uri, onSuccess, onError, options);

   function onSuccess(r) {
      console.log("Code = " + r.responseCode);
      console.log("Response = " + r.response);
      console.log("Sent = " + r.bytesSent);
   }

   function onError(error) {
      alert("An error has occurred: Code = " + error.code);
      console.log("upload error source " + error.source);
      console.log("upload error target " + error.target);
   }
}
```

现在我们可以按`UPLOAD`按钮来触发此功能。我们将得到控制台输出，以确认上传成功。

![Cordova 文件传输上传日志](img/d9fc819e64604663aea3b4058882d291.png)

我们还可以检查服务器以确保文件已上传。