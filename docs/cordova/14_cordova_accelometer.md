# Cordova - 加速度计

* * *

加速度计插件也称为**device-motion**。它用于在三个维度上跟踪设备运动。

## 第 1 步 - 安装加速度计插件

我们将使用**cordova-CLI**安装此插件。**在命令提示符**窗口中键入以下代码。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugindevice-motion 

```

## 第 2 步 - 添加按钮

**在此步骤中，我们将在index.html**文件中添加两个按钮。一个用于获取当前加速度，另一个用于观察加速度变化。

```
<button id = "getAcceleration">GET ACCELERATION</button>
<button id = "watchAcceleration">WATCH ACCELERATION</button>

```

## 第 3 步 - 添加事件监听器

现在让我们将按钮的事件侦听器添加到**index.js内的****onDeviceReady**函数。

 **```
document.getElementById("getAcceleration").addEventListener("click", getAcceleration);
document.getElementById("watchAcceleration").addEventListener(
   "click", watchAcceleration);

```

## 第 4 步 - 创建函数

现在，我们将创建两个函数。第一个函数将用于获取当前加速度，第二个函数将监视加速度，并且每三秒触发一次有关加速度的信息。我们还将添加由**setTimeout函数包装的****clearWatch**函数，以在指定时间范围后停止监视加速。**Frequency**参数用于每三秒触发一次回调函数。

 ****```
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

现在，如果我们按下**“获取加速度”**按钮，我们将获得当前的加速度值。如果我们按下**手表加速**按钮，警报将每三秒触发一次。显示第三个警报后，将调用**clearWatch函数，并且由于我们将超时设置为 10000 毫秒，因此我们不会再收到任何警报。**

![科尔多瓦加速](img/6f6d70ff937b710665263936203581bb.png)******