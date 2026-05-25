# 科尔多瓦 - 文件传输

* * *

该插件用于上传和下载文件。

## 第 1 步 - 安装文件传输插件

我们需要打开**命令提示符**并运行以下命令来安装插件。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-file-transfer

```

## 第 2 步 - 创建按钮

在本章中，我们将向您展示如何上传和下载文件。让我们在**index.html中创建两个按钮**

```
<button id = "uploadFile">UPLOAD</button>
<button id = "downloadFile">DOWNLOAD</button>

```

## 第 3 步 - 添加事件监听器

**事件侦听器将在onDeviceReady**函数内的**index.js**中创建。我们正在添加**点击**事件和**回调**函数。

 ******```
document.getElementById("uploadFile").addEventListener("click", uploadFile);
document.getElementById("downloadFile").addEventListener("click", downloadFile);

```

## 步骤 4A - 下载功能

该函数用于将文件从服务器下载到设备。我们将文件上传到**postimage.org**以使事情变得更简单。您可能想使用自己的服务器。该函数放置在**index.js**中，当按下相应的按钮时就会触发。**uri**是服务器下载链接，**fileURI**是我们设备上 DCIM 文件夹的路径。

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

一旦我们按下**“下载”**按钮，文件就会从**postimg.org**服务器下载到我们的移动设备。我们可以检查指定的文件夹并看到**myFile**在那里。

![Cordova 文件传输下载](img/e086887d2316c0184ef00a2403f2eb42.png)

控制台输出将如下所示 -

![Cordova 文件传输下载日志](img/ecf698477ca351dcb1c24ed89761f6ac.png)

## 步骤 4B - 上传功能

现在让我们创建一个函数来获取文件并将其上传到服务器。同样，我们希望尽可能简化这一点，因此我们将使用**posttestserver.com**在线服务器进行测试。uri 值将被链接以发布到**posttestserver**。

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

现在我们可以按**UPLOAD**按钮来触发此功能。我们将得到控制台输出，以确认上传成功。

![Cordova 文件传输上传日志](img/d9fc819e64604663aea3b4058882d291.png)

我们还可以检查服务器以确保文件已上传。

![Cordova 文件传输上传服务器响应](img/e031ff5348c7d3c5b413ed4592063326.png)******