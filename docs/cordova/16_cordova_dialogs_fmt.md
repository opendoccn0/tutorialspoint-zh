# 科尔多瓦 - 对话

Cordova 对话框插件将调用平台本机对话框 UI 元素。

## 第 1 步 - 安装对话框

在`在命令提示符`窗口中键入以下命令来安装此插件。

```bash
C:\Users\username\Desktop\CordovaProject>cordova plugin add cordova-plugin-dialogs
```

## 第 2 步 - 添加按钮

现在让我们打开`index.html`并添加四个按钮，每个按钮对应一种类型的对话框。

```html
<button id = "dialogAlert">ALERT</button>
<button id = "dialogConfirm">CONFIRM</button>
<button id = "dialogPrompt">PROMPT</button>
<button id = "dialogBeep">BEEP</button>
```

## 第 3 步 - 添加事件监听器

现在我们将在`index.js`的`onDeviceReady`函数中添加事件侦听器。一旦点击相应的按钮，监听器就会调用回调函数。

```javascript
document.getElementById("dialogAlert").addEventListener("click", dialogAlert);
document.getElementById("dialogConfirm").addEventListener("click", dialogConfirm);
document.getElementById("dialogPrompt").addEventListener("click", dialogPrompt);
document.getElementById("dialogBeep").addEventListener("click", dialogBeep);
```

## 步骤 4A - 创建警报功能

由于我们添加了四个事件侦听器，因此我们现在将在`index.js`中为所有事件侦听器创建回调函数。第一个是`dialogAlert`。

```javascript
function dialogAlert() {
   var message = "I am Alert Dialog!";
   var title = "ALERT";
   var buttonName = "Alert Button";
   navigator.notification.alert(message, alertCallback, title, buttonName);

   function alertCallback() {
      console.log("Alert is Dismissed!");
   }
}
```

如果我们单击`警报`按钮，我们将看到警报对话框。

![科尔多瓦警报对话框](img/7113a165fe14f931c3641ac4a1351e90.png)

当我们单击对话框按钮时，控制台上将显示以下输出。

![Cordova 警报对话框已关闭](img/49a45e8855c0ea3abfb885b086efa51a.png)

## 步骤 4B - 创建确认函数

我们需要创建的第二个函数是`dialogConfirm`函数。

```javascript
function dialogConfirm() {
   var message = "Am I Confirm Dialog?";
   var title = "CONFIRM";
   var buttonLabels = "YES,NO";
   navigator.notification.confirm(message, confirmCallback, title, buttonLabels);

   function confirmCallback(buttonIndex) {
      console.log("You clicked " + buttonIndex + " button!");
   }
}
```

当按下`确认`按钮时，将弹出新对话框。

![Cordova 对话框确认](img/d944987264400e9631f94c7fa2de79fc.png)

我们将单击`“是”`按钮来回答问题。以下输出将显示在控制台上。

![Cordova 平台确认已被驳回](img/5b2c6248578ddf053e56b62c03a9d950.png)

## 步骤 4C - 创建提示函数

第三个函数是`dialogPrompt`函数。这允许用户在对话框输入元素中键入文本。

```javascript
function dialogPrompt() {
   var message = "Am I Prompt Dialog?";
   var title = "PROMPT";
   var buttonLabels = ["YES","NO"];
   var defaultText = "Default"
   navigator.notification.prompt(message, promptCallback, 
      title, buttonLabels, defaultText);

   function promptCallback(result) {
      console.log("You clicked " + result.buttonIndex + " button! \n" + 
         "You entered " +  result.input1);
   }
}
```

PROMPT按钮将触发一个对话框，如下图所示。

![Cordova 对话框提示](img/a0116fd6b54a5556e76649a9bfc128d8.png)

在此对话框中，我们可以选择键入文本。我们将在控制台中记录此文本以及单击的按钮。

![Cordova 对话框提示已关闭](img/717491d8e7f9dfefca2352afade696a6.png)

## 步骤 4D - 创建蜂鸣功能

最后一个是`dialogBeep`函数。这用于调用音频蜂鸣通知。`times`参数将设置蜂鸣信号的重复次数。

```javascript
function dialogBeep() {
   var times = 2;
   navigator.notification.beep(times);
}
```

当我们单击`BEEP`按钮时，我们会听到两次通知声，因为`次数`值设置为`2`。