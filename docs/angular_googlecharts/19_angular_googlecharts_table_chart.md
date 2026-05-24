# Angular Google Charts - 表格图表

* * *

表格图表有助于呈现可排序和分页的表格。可以使用格式字符串或直接插入 HTML 作为单元格值来设置表格单元格的格式。数值默认右对齐；布尔值显示为复选标记或十字标记。用户可以使用键盘或鼠标选择单行。列标题可用于排序。滚动期间标题行保持固定。该表触发与用户交互相对应的事件。

[我们已经在Google Charts 配置语法](/angular_googlecharts/angular_googlecharts_configuration_syntax.htm)章节中看到了用于绘制图表的配置。现在，让我们看一个表格图表的示例。

## 配置

我们使用**Table**类来显示表格图表。

```
type = 'Table';

```

## 例子

***应用程序组件.ts***

```
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = "";
   type = 'Table';
   data = [
      ['Mike',  {v: 10000, f: '$10,000'}, true],
      ['Jim',   {v:8000,   f: '$8,000'},  false],
      ['Alice', {v: 12500, f: '$12,500'}, true],
      ['Bob',   {v: 7000,  f: '$7,000'},  true]
   ];
   columnNames = ["Name", "Salary","Full Time Employee"];
   options = { 
     alternatingRowStyle:true,
     showRowNumber:true  
   };
   width = 550;
   height = 400;
}

```

## 结果

验证结果。

![表格图表](img/85dd0da47cb963fe52a4db598ad028e1.png)