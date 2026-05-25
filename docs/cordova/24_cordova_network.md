# 科尔多瓦 - 网络信息

* * *

该插件提供有关设备网络的信息。

## 第1步 - 安装网络信息插件

要安装此插件，我们将打开**命令提示符**并运行以下代码 -

```
C:\Users\username\Desktop\CordovaProject>cordova plugin 
   add cordova-plugin-network-information

```

## 第 2 步 - 添加按钮

让我们在**index.html**中创建一个按钮，用于获取有关网络的信息。

```
<button id = "networkInfo">INFO</button>

```

## 第 3 步 - 添加事件监听器

**我们将在index.js的****onDeviceReady**函数中添加三个事件监听器。一个将监听我们之前创建的按钮的点击，另外两个将监听连接状态的变化。

 **```
document.getElementById("networkInfo").addEventListener("click", networkInfo);
document.addEventListener("offline", onOffline, false);
document.addEventListener("online", onOnline, false);

```

## 第 4 步 - 创建函数

**单击按钮后，**networkInfo函数将返回有关当前网络连接的信息。**我们正在调用**类型**方法。其他函数是**onOffline**和**onOnline**。这些函数正在监听连接的变化，任何变化都会触发相应的警报消息。**

 **```
function networkInfo() {
   var networkState = navigator.connection.type;
   var states = {};
   states[Connection.UNKNOWN]  = 'Unknown connection';
   states[Connection.ETHERNET] = 'Ethernet connection';
   states[Connection.WIFI]     = 'WiFi connection';
   states[Connection.CELL_2G]  = 'Cell 2G connection';
   states[Connection.CELL_3G]  = 'Cell 3G connection';
   states[Connection.CELL_4G]  = 'Cell 4G connection';
   states[Connection.CELL]     = 'Cell generic connection';
   states[Connection.NONE]     = 'No network connection';
   alert('Connection type: ' + states[networkState]);
}

function onOffline() {
   alert('You are now offline!');
}

function onOnline() {
   alert('You are now online!');
}

```

当我们启动连接到网络的应用程序时，**onOnline**函数将触发警报。

![科尔多瓦网络在线](img/e2327050de7e4b92de0ceef75e3a76cf.png)

如果我们按**INFO**按钮，警报将显示我们的网络状态。

![科尔多瓦网络信息](img/d13493461a8aa11f107a86c829c70110.png)

如果我们断开网络连接，**onOffline**函数将被调用。

![科尔多瓦网络离线](img/9d654af1737256528252a7c91386d32c.png)****