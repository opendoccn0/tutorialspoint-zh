# Angular 6 - 模板

* * *

**Angular 6**使用**<ng-template>**作为类似于 Angular 4 的标签，而不是Angular2 中使用的**<template> 。****Angular 4 将<template>**更改为**<ng-template>**的原因是**<template>**标签与 html **<template>**标准标签之间存在名称冲突。它将完全弃用。

现在让我们将模板与**if else**条件一起使用并查看输出。

### 应用程序组件.html

```
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select (change) = "changemonths($event)" name = "month">
      <option *ngFor = "let i of months">{{i}}</option>
   </select>
</div>
<br/>
<div>
   <span *ngIf = "isavailable;then condition1 else condition2">Condition is valid.</span>
   <ng-template #condition1>Condition is valid from template</ng-template>
   <ng-template #condition2>Condition is invalid from template</ng-template>
</div>
<button (click) = "myClickFunction($event)">Click Me</button>

```

对于 Span 标记，我们添加了带有**else条件的****if**语句，并将调用模板条件 1 和 else 条件 2。

 **模板的调用方式如下 -

```
<ng-template #condition1>Condition is valid from template</ng-template>
<ng-template #condition2>Condition is invalid from template</ng-template>

```

如果条件为真，则调用条件 1 模板，否则调用条件 2。

### 应用程序组件.ts

```
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 6 Project!';
   //array of months.
   months = ["January", "February", "March", "April",
      "May", "June", "July", "August", "September",
      "October", "November", "December"];
   isavailable = false;
   myClickFunction(event) {
      this.isavailable = false;
   }
   changemonths(event) {
      alert("Changed month from the Dropdown");
      console.log(event);
   }
}

```

浏览器中的输出如下 -

![应用程序组件.ts 输出](img/8129c1e977b92370f665e492391478eb.png)

变量**isavailable**为 false，因此打印了 condition2 模板。如果单击该按钮，将调用相应的模板。如果你检查浏览器，你会发现你永远不会在 dom 中获得 span 标签。下面的例子将帮助您理解这一点。

![检查浏览器](img/24e54fca601459a721944b9a42fadfc0.png)

如果你检查浏览器，你会发现 dom 没有 span 标签。它的dom**模板中的条件无效。**

下面这行html代码将帮助我们获取dom中的span标签。

```
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select (change) = "changemonths($event)" name = "month">
      <option *ngFor = "let i of months">{{i}}</option>
   </select>
</div>
<br/>
<div>
   <span *ngIf = "isavailable; else condition2">Condition is valid.</span>
   <ng-template #condition1>Condition is valid from template</ng-template>
   <ng-template #condition2>Condition is invalid from template</ng-template>
</div>
<button (click)="myClickFunction($event)">Click Me</button>

```

如果我们删除 then 条件，我们会在浏览器中收到**“条件有效”**消息，并且 span 标签在 dom 中也可用。例如，在**app.component.ts**中，我们将**isavailable**变量设置为 true。

![app.component.ts 可用](img/15afac41e55c975d697feb96024477e1.png) [*打印*](/cgi-bin/printpage.cgi)**