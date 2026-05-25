# Watir - 自动等待

* * *

在本章中，让我们详细了解等待。为了了解自动等待，我们创建了一个简单的测试页面。当用户在文本框中输入文本时，将触发 onchange 事件，并在 3 秒后启用按钮。

Watir 有一个*wait_unit* api 调用，它等待特定的事件或属性。我们将对测试页进行相同的测试，如下所示 -

## 句法

```
browser.button(id: 'btnsubmit').wait_until(&:enabled?)
//here the wait is on the button with id : btnsubmit to be enabled.

```

### 测试等待.html

```
<html>
   <head>
      <title>Testing UI using Watir</title>
   </head>

   <body>
      <script type = "text/javascript">
         function wsentered() {
            setTimeout(function() {
            document.getElementById("btnsubmit").disabled = false; }, 3000);
         }
         function wsformsubmitted() {
            document.getElementById("showmessage").style.display = "";
         }
      </script>

      <div id = "divfirstname">
         Enter First Name : 
         <input type = "text" id = "firstname" name = "firstname" onchange = "wsentered()" />
      </div>
      <br/>
      <br/>
      <button id = "btnsubmit" disabled onclick = "wsformsubmitted();">Submit</button>
      <br/<
      <br/<

      <div id = "showmessage" style = "display:none;color:green;font-size:25px;">l;
         Button is clicked
      </div>
   </body>
</html>

```

## 输出

![自动等待](img/9d3739908562ee92e4b0e5521c4c550e.png)

当您在文本框中输入文本时，您必须等待 3 秒钟才能启用该按钮。

![自动等待](img/6b001b4be637d36215e4190d173ed111.png)

当您单击“提交”按钮时，将显示以下文本 -

![提交按钮](img/a55d6b2b5b9739af90d4430d0383d438.png)

现在，由于我们为启用按钮添加了延迟，因此自动化很难处理此类情况。每当我们有一些延迟或必须等待要定位的元素的某些事件或属性时，我们可以使用 wait_until ，如下所示 -

## 使用 wait_until 的 Watir 代码

```
require 'watir'
b = Watir::Browser.new :chrome
b.goto('http://localhost/uitesting/testwait.html')
t = b.text_field(name: 'firstname')
t.exists?
t.set 'Riya Kapoor'
b.screenshot.save 'waittestbefore.png'
t.value
t.fire_event('onchange')
btn = b.button(id: 'btnsubmit').wait_until(&:enabled?)
btn.fire_event('onclick');
b.screenshot.save 'waittestafter.png'

```

接下来，使用以下命令

```
btn = b.button(id: 'btnsubmit').wait_until(&:enabled?)

```

Watir 将等待按钮启用，然后触发单击事件。捕获的屏幕截图如下所示 -

### 等待测试.png

![等待测试之前](img/eb691eba1a3ebf7590d56c541d0bb4b4.png)

### waittestafter.png

![等待测试之后](img/da53f67c67d1fd004a72d5fab6602b8e.png)