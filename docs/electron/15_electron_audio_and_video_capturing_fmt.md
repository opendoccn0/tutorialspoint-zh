# Electron - 音频和视频捕获

如果您正在构建用于屏幕共享、语音备忘录等的应用程序，音频和视频捕获是重要的特性。如果您需要应用程序来捕获个人资料图片，它们也很有用。

我们将使用`getUserMedia` HTML5 API 通过 Electron 捕获音频和视频流。

## 设置主进程

让我们首先在`main.js`文件中设置主进程，如下所示：

```javascript
const {app, BrowserWindow} = require('electron')
const url = require('url')
const path = require('path')

let win

// Set the path where recordings will be saved
app.setPath("userData", __dirname + "/saved_recordings")

function createWindow() {
   win = new BrowserWindow({width: 800, height: 600})
   win.loadURL(url.format({
      pathname: path.join(__dirname, 'index.html'),
      protocol: 'file:',
      slashes: true
   }))
}

app.on('ready', createWindow)
```

## 创建 HTML 文件

现在我们已经设置了主流程，让我们创建将捕获此内容的 HTML 文件。创建一个名为`index.html`的文件，其中包含以下内容：

```html
<!DOCTYPE html>
<html>
   <head>
      <meta charset = "UTF-8">
      <title>Audio and Video</title>
   </head>

<body>
      <video autoplay></video>
      <script type = "text/javascript">
         function errorCallback(e) {
            console.log('Error', e)
         }

         navigator.getUserMedia({video: true, audio: true}, (localMediaStream) => {
            var video = document.querySelector('video')
            video.src = window.URL.createObjectURL(localMediaStream)
            video.onloadedmetadata = (e) => {
               // Ready to go. Do some stuff.
            };
         }, errorCallback)
      </script>
   </body>
</html>
```

上述程序将生成以下输出：

![音视频流](img/49f0e55bd3cc5912f4fc2c459606585c.png)

您现在可以同时获得来自网络摄像头和麦克风的流。您可以通过网络发送此流或将其保存为您喜欢的格式。

查看有关捕获图像的[MDN 文档](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Taking_still_photos#Capturing_a_frame_from_the_stream)，以从网络摄像头获取图像并存储它们。这是使用 HTML5 `getUserMedia` API 完成的。

## 使用 desktopCapturer 捕获屏幕

您还可以使用 Electron 附带的`desktopCapturer`模块捕获用户桌面。现在让我们看一个如何获取屏幕流的示例。

使用与上面相同的`main.js`文件并编辑`index.html`文件以包含以下内容：

```javascript
desktopCapturer.getSources({types: ['window', 'screen']}, (error, sources) => {
   if (error) throw error
   for (let i = 0; i < sources.length; ++i) {
      if (sources[i].name === 'Your Window Name here!') {
         navigator.webkitGetUserMedia({
            audio: false,
            video: {
               mandatory: {
                  chromeMediaSource: 'desktop',
                  chromeMediaSourceId: sources[i].id,
                  minWidth: 1280,
                  maxWidth: 1280,
                  minHeight: 720,
                  maxHeight: 720
               }
            }
         }, handleStream, handleError)
         return
      }
   }
})

function handleStream (stream) {
   document.querySelector('video').src = URL.createObjectURL(stream)
}

function handleError (e) {
   console.log(e)
}
```

我们使用`desktopCapturer`模块来获取有关每个打开的窗口的信息。现在，您可以根据传递给上述`if`语句的名称捕获特定应用程序或整个屏幕的事件。这只会将屏幕上发生的情况传输到您的应用程序。

![桌面捕捉器](img/2bacf58a83a4bba987621ce0b1ecc01b.png)

你可以参考[这个StackOverflow问题](https://stackoverflow.com/questions/36753288/saving-desktopcapturer-to-video-file-in-electron)来了解详细的用法。