# Cordova - 媒体捕获

* * *

该插件用于访问设备的捕获选项。

## 第 1 步 - 安装媒体捕获插件

要安装此插件，我们将打开**命令提示符**并运行以下代码 -

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-media-capture

```

## 第 2 步 - 添加按钮

由于我们想向您展示如何捕获音频、图像和视频，因此我们将在**index.html**中创建三个按钮。

```
<button id = "audioCapture">AUDIO</button>
<button id = "imageCapture">IMAGE</button>
<button id = "videoCapture">VIDEO</button>

```

## 第 3 步 - 添加事件监听器

下一步是在**index.js**的**onDeviceReady**中添加事件侦听器。

 **```
document.getElementById("audioCapture").addEventListener("click", audioCapture);
document.getElementById("imageCapture").addEventListener("click", imageCapture);
document.getElementById("videoCapture").addEventListener("click", videoCapture);

```

## 步骤 4A - 捕获音频功能

**index.js**中的第一个回调函数是**audioCapture**。要启动录音机，我们将使用**captureAudio**方法。我们使用两个选项 -**限制**将允许每次捕获操作仅记录一个音频剪辑，**持续时间**是声音剪辑的秒数。

```
function audioCapture() {
   var options = {
      limit: 1,
      duration: 10
   };
   navigator.device.capture.captureAudio(onSuccess, onError, options);

   function onSuccess(mediaFiles) {
      var i, path, len;
      for (i = 0, len = mediaFiles.length; i < len; i += 1) {
         path = mediaFiles[i].fullPath;
         console.log(mediaFiles);
      }
   }

   function onError(error) {
      navigator.notification.alert('Error code: ' + error.code, null, 'Capture Error');
   }
}

```

当我们按下**AUDIO**按钮时，录音机将打开。

![Cordova 捕获音频](img/dc68b6e13eb1b59aab9c17adf0fefaf8.png)

控制台将显示返回的用户捕获的对象数组。

![Cordova 捕获音频日志](img/2d0f586dc42e848eab5a64268c0f9cbe.png)

## 步骤 4B - 捕捉图像功能

捕获图像的功能与上一个相同。唯一的区别是我们这次使用**captureImage方法。**

```
function imageCapture() {
   var options = {
      limit: 1
   };
   navigator.device.capture.captureImage(onSuccess, onError, options);

   function onSuccess(mediaFiles) {
      var i, path, len;
      for (i = 0, len = mediaFiles.length; i < len; i += 1) {
         path = mediaFiles[i].fullPath;
         console.log(mediaFiles);
      }
   }

   function onError(error) {
      navigator.notification.alert('Error code: ' + error.code, null, 'Capture Error');
   }
}

```

现在我们可以单击**IMAGE**按钮来启动相机。

![科尔多瓦捕获图像](img/0b93f94a46d2863c16a1cc888eb1a9bf.png)

当我们拍照时，控制台将记录带有图像对象的数组。

![Cordova 捕获图像日志](img/61f96160d884d9177abe32ce7e32bf1f.png)

## 步骤 4C - 捕捉视频功能

让我们重复捕捉视频的相同概念。这次我们将使用**videoCapture方法。**

```
function videoCapture() {
   var options = {
      limit: 1,
      duration: 10
   };
   navigator.device.capture.captureVideo(onSuccess, onError, options);

   function onSuccess(mediaFiles) {
      var i, path, len;
      for (i = 0, len = mediaFiles.length; i < len; i += 1) {
         path = mediaFiles[i].fullPath;
         console.log(mediaFiles);
      }
   }

   function onError(error) {
      navigator.notification.alert('Error code: ' + error.code, null, 'Capture Error');
   }
}

```

如果我们按下**VIDEO**按钮，相机将打开，我们可以录制视频。

![Cordova 捕捉视频](img/146843119b8d96c66118188b2fca1c86.png)

视频保存后，控制台将再次返回数组。这次里面有视频对象。

![Cordova 捕获视频日志](img/6e0c9abcc605ad65c268fdac5d801473.png)**