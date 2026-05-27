# Watir - 浏览器 Windows

您会遇到我们必须使用弹出窗口或打开新浏览器窗口的情况。在本章中，我们将讨论如何使用 Watir 测试此类情况。

## 句法

```
browser.window
```

这里给出了我们要测试的一个工作示例：

```html
<html>
   <head>
      <title>Testing UI using Watir</title>
   </head>

   <body>
      <script type = "text/javascript">
         function wsclick() {
            var myWindow = window.open(
               "https://www.google.com/", "mywindow", "width = 1000,height = 500");
         }
      </script>

      <form name = "myform" method = "POST">
         <div>
            <br>
            <input type = "button" id = "btnsubmit" name = "btnsubmit" value = "submit" onclick = "wsclick()"/>
            <br>
         </div>
      </form>
      <br/>
   </body>
</html>
```

### 输出

![浏览器窗口](img/230eb4066f7553048742644584c767a5.png)

单击“打开窗口”按钮，将打开弹出窗口。在这里，我们给出的网址是[www.google.com](https://www.google.com/)。现在让我们使用 Watir 进行相同的测试。

## 例子

```ruby
require 'watir'
b = Watir::Browser.new :chrome
b.goto('http://localhost/uitesting/windowpopup.html')
b.button(id: 'btnsubmit').click
b.window(title: 'Google').use do
   b.screenshot.save 'popupwindow.png'
   t = b.text_field(class: 'gLFyf')
   t.set 'Watir'
   b.screenshot.save 'popupwindowbefore.png'
   b.button(name: 'btnK').click
   b.screenshot.save 'popupwindowafter.png'
end
```

我们拍摄的屏幕截图如下：

### `popupwindow.png`

![使用链接输出](img/242a8e4d30456be4f6609d7587d92b13.png)

### `popupwindowbefore.png`

![之前弹出窗口](img/2280db4908673b528e5fefe7b705dfd9.png)

### `popupwindowafter.png`

![之后弹出窗口](img/e2e456fac52dca800bb60d616bb67050.png)