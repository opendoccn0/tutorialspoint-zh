# Watir - 捕获屏幕截图

* * *

捕获屏幕截图的能力是 `Watir` 提供的有趣功能之一。在测试自动化过程中，您可以截取屏幕截图并保存屏幕。如果发生任何错误，可以通过屏幕截图记录相同的错误。

下面讨论一个简单的示例以及我们截取屏幕截图的测试页面 -

## 句法

```
browser.screenshot.save 'nameofimage.png'
```

## 测试页

```
<html>
   <head>
      <title>Testing UI using Watir</title>
   </head>

   <body>
      <script type = "text/javascript">
         function wsentered() {
            console.log("inside wsentered");
            var firstname = document.getElementById("firstname");

            if (firstname.value != "") {
               document.getElementById("displayfirstname").innerHTML = 
                  "The name entered is : " + firstname.value;

               document.getElementById("displayfirstname").style.display = "";
            }
         }
      </script>
      <div id = "divfirstname">
         Enter First Name :
         <input type = "text" id = "firstname" name = "firstname" onchange = "wsentered()" />
      </div>
      <br/>
      <br/>
      <div style = "display:none;" id = "displayfirstname"></div>
   </body>
</html>
```

## 例子

```
require 'watir'
b = Watir::Browser.new :chrome
b.goto('http://localhost/uitesting/textbox.html')
t = b.text_field(id: 'firstname') // using the id of the textbox to locate the textbox
t.exists?
t.set 'Riya Kapoor'
b.screenshot.save 'textboxbefore.png'
t.value
t.fire_event('onchange')
b.screenshot.save 'textboxafter.png'
```

我们使用 `Watir` 拍摄的屏幕截图如下所示 -

### 之前的文本框.png

![使用身份证](img/2471172e2e49643903a7bc9064289dd5.png)

### 文本框后.png

![使用 ID 元素](img/7501d985ffddad97c55de00d0d9c6dd6.png)