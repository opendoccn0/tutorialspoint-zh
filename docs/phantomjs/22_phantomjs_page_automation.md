# PhantomJS - 页面自动化

* * *

PhantomJS 借助其网页模块 API 可以操作网页，执行 DOM 操作、点击按钮等操作。

## 从页面获取图像

以下程序展示了如何使用 PhantomJS 从页面获取图像。

```
var wpage = require('webpage').create();
wpage.onConsoleMessage = function(str) {
   console.log(str.length);
}
wpage.open("http://phantomjs.org", function(status) {
   console.log(status);
   var element = wpage.evaluate(function() {
      var imgdata =  document.querySelectorAll('img');
      var imgsrc = [];

      if (imgdata) {
         for (var i in imgdata) {
            imgsrc.push(imgdata[0].src);
         }
      }
      return imgsrc;
   });
   console.log(JSON.stringify(element));
});

```

上述程序生成以下**输出**。

```
Success 
["http://phantomjs.org/img/phantomjslogo.png","http://phantomjs.org/img/phantom 
js-logo.png","http://phantomjs.org/img/phantomjslogo.png","http://phantomjs.org 
/img/phantomjs-logo.png"]

```

可以使用**injectJS 网页方法**在页面中包含外部JavaScript 。有许多属性和方法，可以帮助页面自动化并做许多其他事情。您可以参考网页模块，其中详细解释了属性和方法。