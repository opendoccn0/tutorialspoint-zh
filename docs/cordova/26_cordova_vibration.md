# 科尔多瓦 - 振动

* * *

该插件用于连接设备的振动功能。

## 第 1 步 - 安装振动插件

我们可以通过运行以下代码在**命令提示符**窗口中安装此插件-

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-vibration

```

## 第 2 步 - 添加按钮

安装插件后，我们可以在**index.html**中添加按钮，稍后将使用这些按钮来触发振动。

```
<button id = "vibration">VIBRATION</button>
<button id = "vibrationPattern">PATTERN</button>

```

## 第 3 步 - 添加事件监听器

现在我们将在**index.js的****onDeviceReady**中添加事件监听器。

 **```
document.getElementById("vibration").addEventListener("click", vibration);
document.getElementById("vibrationPattern").addEventListener("click", vibrationPattern);

```

## 第 4 步 - 创建函数

这个插件非常容易使用。我们将创建两个函数。

```
function vibration() {
   var time = 3000;
   navigator.vibrate(time);
}

function vibrationPattern() {
   var pattern = [1000, 1000, 1000, 1000];
   navigator.vibrate(pattern);
}

```

第一个函数是获取时间参数。该参数用于设置振动的持续时间。**一旦我们按下振动**按钮，设备将振动三秒钟。

第二个功能是使用**模式**参数。该数组将要求设备振动一秒钟，然后等待一秒钟，然后再次重复该过程。**