# 科尔多瓦 - 设备

* * *

该插件用于获取有关用户设备的信息。

## 第 1 步 - 安装设备插件

**要安装此插件，我们需要在命令提示符**中运行以下代码片段。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-device

```

## 第 2 步 - 添加按钮

我们将像使用其他 Cordova 插件一样使用此插件。让我们在**index.html**文件中添加一个按钮。该按钮将用于获取有关设备的信息。

```
<button id = "cordovaDevice">CORDOVA DEVICE</button>

```

## 第 3 步 - 添加事件监听器

**Cordova 插件在deviceready**事件之后可用，因此我们将事件侦听器放置在**index.js的****onDeviceReady**函数内。

 **```
document.getElementById("cordovaDevice").addEventListener("click", cordovaDevice);	

```

## 第 4 步 - 创建函数

以下函数将展示如何使用插件提供的所有可能性。我们将其放置在**index.js**中。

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

![Cordova 设备警报](img/0963aae4e498b0cd0f5c5efccdeb6f9c.png)**