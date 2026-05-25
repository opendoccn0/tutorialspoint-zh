# Angular Google Charts - 配置语法

在本章中，我们将展示在 Angular 中使用 Google Chart API 绘制图表所需的配置。

## 第 1 步 - 创建 Angular 应用程序

按照以下步骤更新我们在 *Angular 6 - 项目设置* 章节中创建的 Angular 应用程序 -

| 步 | 描述 |
| --- | --- |
| 1 | 创建一个名为 `googleChartsApp` 的项目，如 **Angular 6 - 项目设置** 一章中所述。 |
| 2 | 如下所述修改 `app.module.ts`、`app.component.ts` 和 `app.component.html`。保持其余文件不变。 |
| 3 | 编译并运行应用程序以验证实现逻辑的结果。 |

以下是修改后的模块描述符 `app.module.ts` 的内容。

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';
import { GoogleChartsModule } from 'angular-google-charts';
@NgModule({
   declarations: [
      AppComponent   
   ],
   imports: [
      BrowserModule,GoogleChartsModule
   ],
   providers: [], bootstrap: [AppComponent]
})
export class AppModule { }
```

以下是修改后的 HTML 主机文件 `app.component.html` 的内容。

```html
<google-chart #chart
   [title]="title"
   [type]="type"
   [data]="data"
   [columnNames]="columnNames"
   [options]="options"
   [width]="width"
   [height]="height">
</google-chart>
```

了解配置后，我们最终会看到更新后的 `app.component.ts`。

## 第 2 步 - 使用配置

### 设置标题

```typescript
title = 'Browser market shares at a specific website, 2014';
```

### 设置图表类型

```typescript
type='PieChart';
```

### 数据

配置要在图表上显示的数据。

```typescript
data = [
   ['Firefox', 45.0],
   ['IE', 26.8],
   ['Chrome', 12.8],
   ['Safari', 8.5],
   ['Opera', 6.2],
   ['Others', 0.7] 
];
```

### 列名

配置要显示的列名称。

```typescript
columnNames = ['Browser', 'Percentage'];
```

### 选项

配置其他选项。

```typescript
options = {
   colors: ['#e0440e', '#e6693e', '#ec8f6e', '#f3b49f', '#f6c7b6'], is3D: true
};
```

### 例子

考虑以下示例以进一步理解配置语法 -

**`app.component.ts`**

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Browser market shares at a specific website, 2014';
   type = 'PieChart';
   data = [
      ['Firefox', 45.0],
      ['IE', 26.8],
      ['Chrome', 12.8],
      ['Safari', 8.5],
      ['Opera', 6.2],
      ['Others', 0.7] 
   ];
   columnNames = ['Browser', 'Percentage'];
   options = {    
   };
   width = 550;
   height = 400;
}
```

### 结果

验证结果。

![基本饼图](img/01b0689bba3cdfbe90125c307ad8f834.png)