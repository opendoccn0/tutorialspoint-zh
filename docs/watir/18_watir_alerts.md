# Watir - 警报

* * *

在本章中，我们将了解如何使用 Watir 处理警报。

## 句法

```
browser.alert.exists?
browser.alert.ok
browser.alert.close

```

## 测试页

```
<html>
   <head>
      <title>Testing Alerts Using Watir</title>
   </head>

   <body>
      <script type = "text/javascript">
         function wsformsubmitted() {
            alert("Button is Clicked !");
         }
      </script>
      <button id = "btnsubmit" onclick = "wsformsubmitted();">Submit</button>
   </body>
</html>

```

## Watir密码

```
require 'watir'
b = Watir::Browser.new :chrome
b.goto('http://localhost/uitesting/testalert.html')
b.button(id: 'btnsubmit').click
b.alert.ok
b.screenshot.save 'alerttest.png'

```

输出alerttest.png如下所示 -

![警报测试](img/8818244a2c251291c860068fe6bfa00b.png)