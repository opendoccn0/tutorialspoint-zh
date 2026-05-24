# Aurelia - 活动

* * *

在本章中，您将了解 Aurelia 事件。

## 事件代表

甚至委托也是一个有用的概念，其中事件处理程序附加到一个顶级元素而不是 DOM 上的多个元素。这将提高应用程序的内存效率，应尽可能使用。

这是通过 Aurelia 框架使用事件委托的简单示例。**我们的视图将有一个附加了click.delegate**事件的按钮。

### 应用程序.html

```
<template>
   <button click.delegate = "myFunction()">CLICK ME</button>
</template>

```

单击按钮后，将调用**myFunction() 。**

### 应用程序.js

```
export class App {
   myFunction() {
      console.log('The function is triggered...');
   }
}

```

我们将得到以下输出。

![Aurelia 活动代表](img/c96732241995b8d8c869b25539a24fdd.png)

## 事件触发

在某些情况下，您无法使用委派。有些 JavaScript 事件不支持委托；iOS 支持某些元素。[要了解哪些事件允许委派，您可以在此处](https://developer.mozilla.org/en-US/)搜索任何事件的**气泡**属性。在这些情况下，您可以使用**trigger()**方法。

 ****可以使用click.trigger**创建与上述示例相同的功能。

### 应用程序.html

```
<template>
   <button click.trigger = "myFunction()">CLICK ME</button>
</template>

```

### 应用程序.js

```
export class App {
   myFunction() {
      console.log('The function is triggered...');
   }
}

```**