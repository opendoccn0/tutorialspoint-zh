# 科尔多瓦 - 后退按钮

* * *

## 处理后退按钮

您通常需要使用 Android 后退按钮来实现某些应用程序功能，例如返回上一屏幕。为了能够实现您自己的功能，您首先需要禁止在按下后退按钮时退出应用程序。

```
document.addEventListener("backbutton", onBackKeyDown, false);  
function onBackKeyDown(e) { 
   e.preventDefault(); 
   alert('Back Button is Pressed!'); 
}

```

现在，当我们按下原生 Android 后退按钮时，警报将出现在屏幕上，而不是退出应用程序。这是通过使用**e.preventDefault()**来完成的。

![事件后退按钮](img/35145cd3b54ee26083d1d95fa565fc71.png)