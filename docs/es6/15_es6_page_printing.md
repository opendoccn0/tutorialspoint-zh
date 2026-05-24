# ES6 - 页面打印

* * *

很多时候，您希望在网页上放置一个按钮，以通过实际打印机打印该网页的内容。JavaScript 可帮助您使用窗口对象的打印功能来实现此功能。

JavaScript 打印函数**window.print()**执行时会打印当前网页。您可以使用 onclick 事件直接调用此函数，如下例所示。

## 例子

```
<html> 
   <body> 
      <form> 
         <input type = "button" value = "Print" onclick = "window.print()"/> 
      </form> 
   </body> 
</html>

```

成功执行上述代码后将显示以下输出。

![页面打印](img/52a634113937c20b6eb55dcae713a82d.png)