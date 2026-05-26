# Electron - 定义快捷方式

我们通常会记住每天在电脑上使用的所有应用程序的某些快捷方式。为了让用户感觉应用程序直观且易于访问，您必须允许用户使用快捷方式。

## 使用 globalShortcut 模块

我们将使用 `globalShortcut` 模块来定义应用程序中的快捷方式。请注意，`加速器` 是可以包含多个修饰符和键代码的字符串，由 `+` 字符组合。这些加速器用于定义整个应用程序中的键盘快捷键。

## 示例：注册快捷方式

让我们考虑一个例子并创建一个快捷方式。为此，我们将遵循对话框示例，其中我们使用打开对话框来打开文件。我们将注册一个 `CommandOrControl+O` 快捷方式来打开对话框。

### main.js 代码

我们的 `main.js` 代码将保持与以前相同。因此，创建一个新的 `main.js` 文件并在其中输入以下代码：

```javascript
const {app, BrowserWindow} = require('electron')
const url = require('url')
const path = require('path')
const {ipcMain} = require('electron')

let win

function createWindow() {
   win = new BrowserWindow({width: 800, height: 600})
   win.loadURL(url.format ({
      pathname: path.join(__dirname, 'index.html'),
      protocol: 'file:',
      slashes: true
   }))
}

ipcMain.on('openFile', (event, path) => {
   const {dialog} = require('electron')
   const fs = require('fs')
   dialog.showOpenDialog(function (fileNames) {

// fileNames is an array that contains all the selected
      if(fileNames === undefined)
         console.log("No file selected")
      else
         readFile(fileNames[0])
   })

function readFile(filepath){
      fs.readFile(filepath, 'utf-8', (err, data) => {
         if(err){
            alert("An error ocurred reading the file :" + err.message)
            return
         }

// handle the file content
         event.sender.send('fileData', data)
      })
   }
})

app.on('ready', createWindow)
```

每当我们的主进程从渲染器进程接收到 `openFile` 消息时，此代码就会弹出打开对话框。早些时候，每当应用程序运行时都会弹出此对话框。现在让我们限制它仅在按下 `CommandOrControl+O` 时打开。

### index.html 代码

现在创建一个包含以下内容的新 `index.html` 文件：

```html
<!DOCTYPE html>
<html>
   <head>
      <meta charset = "UTF-8">
      <title>File read using system dialogs</title>
   </head>

<body>
      <p>Press CTRL/CMD + O to open a file. </p>
      <script type = "text/javascript">
         const {ipcRenderer, remote} = require('electron')
         const {globalShortcut} = remote
         globalShortcut.register('CommandOrControl+O', () => {
            ipcRenderer.send('openFile', () => {
               console.log("Event sent.");
            })

ipcRenderer.on('fileData', (event, data) => {
               document.write(data)
            })
         })
      </script>
   </body>
</html>
```

我们注册了一个新的快捷方式并传递了一个回调，每当我们按下该快捷方式时就会执行该回调。当我们不需要快捷方式时，我们可以取消注册它们。

现在，一旦打开应用程序，我们将收到使用刚刚定义的快捷方式打开文件的消息。

![打开对话框](img/9c8dfcabd737c3176e962379bbed2ba9.png)

通过允许用户为定义的操作选择自己的快捷方式，可以对这些快捷方式进行自定义。