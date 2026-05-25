# Aurelia - 绑定Behave

在本章中，您将学习如何使用`Behave`。您可以将绑定`Behave`视为一个过滤器，它可以更改绑定数据并以不同的格式显示它。

## 风门

此`Behave`用于设置进行某些绑定更新的频率。我们可以使用`throttle`来减慢输入视图模型的更新速度。考虑上一章的例子。默认速率为`200 毫秒`。我们可以通过在输入中添加`&throttle:2000`将其更改为`2 秒`。

### 应用程序.js

```javascript
export class App {  
   constructor() {
      this.myData = 'Enter some text!';
   }
}
```

### 应用程序.html

```html
<template>
   <input id = "name" type = "text" value.bind = "myData & throttle:2000" />
   <h3>${myData}</h3>
</template>
```

![Aurelia 绑定Behave限制](img/ce9565c68bee81fba713c8ac4a05277f.png)

## 去抖动

`debounce`几乎与`throttle`相同。不同之处在于，`debounce`将在用户停止输入后更新绑定。如果用户停止键入两秒钟，以下示例将更新绑定。

### 应用程序.js

```javascript
export class App {  
   constructor() {
      this.myData = 'Enter some text!';
   }
}
```

### 应用程序.html

```html
<template>
   <input id = "name" type = "text" value.bind = "myData & debounce:2000" />
   <h3>${myData}</h3>
</template>
```

## 一度

`oneTime`是最有效的`Behave`表现方式。当您知道数据应该只绑定一次时，您应该始终使用它。

### 应用程序.js

```javascript
export class App {  
   constructor() {
      this.myData = 'Enter some text!';
   }
}
```

### 应用程序.html

```html
<template>
   <input id = "name" type = "text" value.bind = "myData & oneTime" />
   <h3>${myData}</h3>
</template>
```

上面的示例将文本绑定到视图。但是，如果我们更改默认文本，则不会发生任何情况，因为它仅绑定一次。