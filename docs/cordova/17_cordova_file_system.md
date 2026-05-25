# 科尔多瓦 - 文件系统

* * *

该插件用于操作用户设备上的本机文件系统。

## 第 1 步 - 安装文件插件

**我们需要在命令提示符**下运行以下代码来安装此插件。

```
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-file

```

## 第 2 步 - 添加按钮

在这个例子中，我们将向您展示如何创建文件、写入文件、读取文件和删除文件。因此，我们将在**index.html**中创建四个按钮。我们还将添加**文本区域**，其中将显示文件的内容。

```
<button id = "createFile">CREATE FILE</button>
<button id = "writeFile">WRITE FILE</button>
<button id = "readFile">READ FILE</button>
<button id = "removeFile">DELETE FILE</button>
<textarea id = "textarea"></textarea>

```

## 第 3 步 - 添加事件监听器

**我们将在onDeviceReady**函数内的**index.js**中添加**事件侦听器**，以确保在使用插件之前一切都已启动。

 ****```
document.getElementById("createFile").addEventListener("click", createFile);
document.getElementById("writeFile").addEventListener("click", writeFile);
document.getElementById("readFile").addEventListener("click", readFile);
document.getElementById("removeFile").addEventListener("click", removeFile);

```

## 步骤 4A - 创建文件功能

该文件将在设备上的应用程序根文件夹中创建。为了能够访问根文件夹，您需要提供对文件夹的**超级用户访问权限。**在我们的例子中，根文件夹的路径是**\data\data\com.example.hello\cache**。目前该文件夹是空的。

![Cordova 文件根为空](img/1a89ee93f11ce5f24def3f47b3df1942.png)

现在让我们添加一个将创建 log.txt 文件的函数。我们将在**index.js**中编写此代码并向文件系统发送请求。此方法使用 WINDOW.TEMPORARY 或 WINDOW.PERSISTENT。存储所需的大小以字节为单位（在我们的例子中为 5MB）。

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

现在我们可以按**“创建文件”**按钮，警报将确认我们已成功创建文件。

![科尔多瓦文件创建](img/2d1ab5ada2b3843def6594a23448cbf7.png)

现在，我们可以再次检查我们的应用程序根文件夹，我们可以在那里找到我们的新文件。

![科尔多瓦文件根](img/3b26f9bae6cd1ac10ed5a21e46a15214.png)

## 步骤 4B - 写入文件功能

在此步骤中，我们将向文件写入一些文本。我们将再次向文件系统发送请求，然后创建文件写入器，以便能够写入我们分配给**blob变量的****Lorem Ipsum**文本。

 **```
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

按下**“写入文件”**按钮后，警报将通知我们写入成功，如下图所示。

![科尔多瓦文件写入](img/97fa04ce0261c27772ce989a5bfa7839.png)

现在我们可以打开**log.txt**，看到里面写着**Lorem Ipsum 。**

![Cordova 文件根日志文本](img/de53d78d3592dda964b306cab2445667.png)

## 步骤 4C - 读取文件功能

在此步骤中，我们将读取 log.txt 文件并将其显示在**textarea**元素中。我们将向文件系统发送请求并获取文件对象，然后创建**reader**。当阅读器加载时，我们会将返回值分配给**textarea**。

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

当我们单击**“读取文件”**按钮时，文件中的文本将写入**textarea**内。

![科尔多瓦文件读取](img/0a8eeb0afcd0570bc56fcf9ff75e9d53.png)

## 步骤 4D - 删除文件功能

最后我们将创建删除**log.txt**文件的函数。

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

现在，我们可以按**“删除文件”**按钮从应用程序根文件夹中删除该文件。该警报将通知我们删除操作成功。

![科尔多瓦文件删除](img/80a8d6c960254d426aa731a58cbaa2b1.png)

如果我们检查应用程序根文件夹，我们会发现它是空的。

![Cordova 文件根为空](img/1a89ee93f11ce5f24def3f47b3df1942.png)******