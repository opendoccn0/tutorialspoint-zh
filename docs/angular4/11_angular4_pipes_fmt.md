# Angular 4 - 管道

在本章中，我们将讨论 Angular 4 中的管道是什么。管道之前在 Angular1 中称为过滤器，在 Angular 2 和 4 中称为管道。

`|` 字符用于转换数据。以下是相同的语法：

```
{{ Welcome to Angular 4 | lowercase}}
```

它接受整数、字符串、数组和日期作为输入，并用 `|` 分隔，转换为需要的格式并在浏览器中显示。

让我们考虑一些使用管道的示例。

在这里，我们要显示大写的文本。这可以使用管道来完成，如下所示。

在 `app.component.ts` 文件中，我们定义了 `title` 变量：

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})

export class AppComponent {
   title = 'Angular 4 Project!';
}
```

以下代码行进入 `app.component.html` 文件：

```html
<b>{{title | uppercase}}</b><br/>
<b>{{title | lowercase}}</b>
```

浏览器显示如下图所示：

![大写小写](img/b2e77a2e915acb7e67f66cdff2474f6b.png)

Angular 4 提供了一些内置管道。下面列出了管道：

*   `lowercase` 管
*   `uppercase` 管
*   `date` 管
*   `currency` 管道
*   `json` 管道
*   `percent` 管道
*   `number` 十进制管道
*   `slice` 管

我们已经看到了 `lowercase` 和 `uppercase` 的管道。现在让我们看看其他管道是如何工作的。

以下代码行将帮助我们在 `app.component.ts` 文件中定义所需的变量：

```typescript
import { Component } from '@angular/core';

@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})

export class AppComponent {
   title = 'Angular 4 Project!';
   todaydate = new Date();
   jsonval = {name:'Rox', age:'25', address:{a1:'Mumbai', a2:'Karnataka'}};
   months = ["Jan", "Feb", "Mar", "April", "May", "Jun",
             "July", "Aug", "Sept", "Oct", "Nov", "Dec"];
}
```

我们将使用 `app.component.html` 文件中的管道：

```html
<!--The content below is only a placeholder and can be replaced.-->
<div style = "width:100%;">
   <div style = "width:40%;float:left;border:solid 1px black;">
      <h1>Uppercase Pipe</h1>
      <b>{{title | uppercase}}</b><br/>

      <h1>Lowercase Pipe</h1>
      <b>{{title | lowercase}}</b>

      <h1>Currency Pipe</h1>
      <b>{{6589.23 | currency:"USD"}}</b><br/>
      <b>{{6589.23 | currency:"USD":true}}</b> //Boolean true is used to get the sign of the currency.

      <h1>Date pipe</h1>
      <b>{{todaydate | date:'d/M/y'}}</b><br/>
      <b>{{todaydate | date:'shortTime'}}</b>

      <h1>Decimal Pipe</h1>
      <b>{{ 454.78787814 | number: '3.4-4' }}</b> // 3 is for main integer, 4 -4 are for integers to be displayed.
   </div>

   <div style = "width:40%;float:left;border:solid 1px black;">
      <h1>Json Pipe</h1>
      <b>{{ jsonval | json }}</b>
      <h1>Percent Pipe</h1>
      <b>{{00.54565 | percent}}</b>
      <h1>Slice Pipe</h1>
      <b>{{months | slice:2:6}}</b> 
      // here 2 and 6 refers to the start and the end index
   </div>
</div>
```

以下屏幕截图显示了每个管道的输出：

![每个管道的输出](img/59a918fc4d82b2a0f2503a4aaef8c553.png)

![每个 Pipe-2 的输出](img/d3963d6db5fe6f46cce736056597402b.png)

## 如何创建自定义管道？

为了创建自定义管道，我们创建了一个新的 `.ts` 文件。在这里，我们要创建 `sqrt` 自定义管道。我们为该文件指定了相同的名称，如下所示：

```typescript
import {Pipe, PipeTransform} from '@angular/core';
@Pipe ({
   name : 'sqrt'
})
export class SqrtPipe implements PipeTransform {
   transform(val : number) : number {
      return Math.sqrt(val);
   }
}
```

要创建自定义管道，我们必须从 `@angular/core` 导入 `Pipe` 和 `PipeTransform`。在 `@Pipe` 指令中，我们必须为管道指定名称，该名称将在 `.html` 文件中使用。由于我们正在创建 `sqrt` 管道，因此我们将其命名为 `sqrt`。

当我们继续进行时，我们必须创建该类，类名称为 `SqrtPipe`。此类将实现 `PipeTransform`。

类中定义的 `transform` 方法将参数作为数字，并返回开平方根后的数字。

由于我们创建了一个新文件，因此我们需要在 `app.module.ts` 中添加相同的内容。这是按如下方式完成的：

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';

import { NewCmpComponent } from './new-cmp/new-cmp.component';
import { ChangeTextDirective } from './change-text.directive';
import { SqrtPipe } from './app.sqrt';

@NgModule({
   declarations: [
      SqrtPipe,
      AppComponent,
      NewCmpComponent,
      ChangeTextDirective
   ],

   imports: [
      BrowserModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

我们创建了 `app.sqrt.ts` 类。我们必须在 `app.module.ts` 中导入相同的内容并指定文件的路径。它还必须包含在声明中，如上所示。

现在让我们看看对 `app.component.html` 文件中的 `sqrt` 管道进行的调用：

```html
<h1>Custom Pipe</h1>
<b>Square root of 25 is: {{25 | sqrt}}</b>
<br/>
<b>Square root of 729 is: {{729 | sqrt}}</b>
```

输出如下：

![定制管材](img/c89e0f6d5c6731e7debda46acb48db20.png)