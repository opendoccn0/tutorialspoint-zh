# PhantomJS - 屏幕截图

PhantomJS 在截取网页并将网页转换为 PDF 方面非常有帮助。我们在这里给出了一个简单的例子来演示它是如何工作的。

## 例子

```javascript
var page = require('webpage').create();
page.open('http://phantom.org/',function(status){
   page.render('phantom.png');
   phantom.exit();
});
```

执行上述程序，输出将保存为`phantom.png`。

![最优解](img/14220fc452bdc0537f74a7d0404ebcfa.png)

## 将网页转换为 PDF

PhantomJS 还可以帮助将网页转换为 PDF，并添加页眉和页脚。查看以下示例以了解其工作原理。

```javascript
var wpage = require('webpage').create(); 
var url = "https://en.wikipedia.org/wiki/Main_Page"; 
var output = "test.pdf";

wpage.paperSize = { 
   width: screen.width+'px', 
   height: '1500px',
   margin: {
      'top':'50px', 
      'left':'50px', 
      'rigtht':'50px' 
   }, 
   orientation:'portrait', 
   header: { 
      height: "1cm", 
      contents: phantom.callback(function(pageNumber, nPages) { 
         return "<h5>Header <b>" + pageNumber + " / " + nPages + "</b></h5>"; 
      }) 
   }, 
   footer: { 
      height: "1cm", 
      contents: phantom.callback(function(pageNumber, nPages) {   
         return "<h5>Footer <b>" + pageNumber + " / " + nPages + "</b></h5>"; 
      }) 
   } 
} 
wpage.open(url, function (status) { 
   if (status !== 'success') { 
      console.log('Page is not opening'); 
      phantom.exit(); 
   } else { 
      wpage.render(output); 
      phantom.exit();     
   } 
});
```

上述程序生成以下输出。

```
The above will convert the page into pdf and will be saved in test.pdf
```

## 将画布转换为图像

Phantomjs 可以轻松地将 Canvas 转换为 Image。查看以下示例以了解其工作原理。

```javascript
var page = require('webpage').create(); 
page.content = '<html><body><canvas id="surface" width="400" height="400"></canvas></body></html>';

page.evaluate(function() {
   var context,el; 
   el = document.getElementById('surface');
   context = el.getContext('2d'); 
   context.font = "30px Comic Sans MS"; 
   context.fillStyle = "red"; 
   context.textAlign = "center"; 
   context.fillText("Welcome to PhantomJS ", 200, 200);

   document.body.style.backgroundColor = 'white'; 
   document.body.style.margin = '0px'; 
}); 
page.render('canvas.png'); 
phantom.exit();
```

上述程序生成以下输出。

![欢迎幻影](img/631cc5a29582015bedfb104767eaee44.png)