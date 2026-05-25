# Cordova - 设备方向

* * *

指南针用于显示相对于地理北基点的方向。

## 第 1 步 - 安装设备方向插件

打开**命令提示符**窗口并运行以下命令。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin 
   add cordova-plugindevice-orientation

```

## 第 2 步 - 添加按钮

该插件类似于**加速**插件。现在让我们在**index.html**中创建两个按钮。

```
<button id = "getOrientation">GET ORIENTATION</button>
<button id = "watchOrientation">WATCH ORIENTATION</button>

```

## 第 3 步 - 添加事件监听器

**现在，我们将在index.js的****onDeviceReady**函数内添加**事件侦听器**。

 ****```
document.getElementById("getOrientation").addEventListener("click", getOrientation);
document.getElementById("watchOrientation").addEventListener("click", watchOrientation);

```

## 第 4 步 - 创建函数

我们将创建两个函数；第一个函数将生成当前加速度，另一个函数将检查方向变化。您可以看到我们再次使用**频率**选项来监视每三秒发生的变化。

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

![科尔多瓦指南针错误](img/138005e9db6f4f90804a3e14836b7856.png)****