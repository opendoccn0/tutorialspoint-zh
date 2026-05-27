# Watir - 使用 Ifframe

Watir 提供易于使用的语法来处理 iframe。

## 句法

```
browser.iframe(id: 'myiframe') 
// will get the reference of the iframe where we want to input details.
```

为了了解如何处理 iframe 并定位 iframe 内的元素，在本章中，我们将使用一个示例。

## 例子

### 主要.html

```html
<html>
   <head>
      <title>Testing using Watir</title>
   </head>
   <body>
      <iframe src = "test1.html" id = "myiframe" width = "500" height = "100"></iframe>
   </body>
</html>
```

### 测试1.html

```html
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

### 输出

![内嵌框架](img/6c6d090f8ceb122afc79190d3386c756.png)

在上面的示例中，条目表单是在 iframe 内定义的。下面给出了 Watir 代码，它将帮助我们找到它并测试表单 -

### Watir代码

```ruby
require 'watir'
b = Watir::Browser.new :chrome
b.goto('http://localhost/uitesting/main.html')
t = b.iframe(id: 'myiframe').text_field
t.set 'Riya Kapoor'
b.screenshot.save 'iframetestbefore.png'
t.fire_event('onchange')
b.screenshot.save 'iframetestafter.png'
```

Watir 代码用于在此处给出的 url 中定位 iframe -

```ruby
t = b.iframe(id: 'myiframe').text_field
```

我们使用了标签名称 `iframe` 和 iframe 的 `id`，如上所示。

上述代码的屏幕截图如下所示 -

### iframetestbefore.png

![使用身份证](img/2471172e2e49643903a7bc9064289dd5.png)

### iframetestafter.png

![使用 ID 元素](img/7501d985ffddad97c55de00d0d9c6dd6.png)