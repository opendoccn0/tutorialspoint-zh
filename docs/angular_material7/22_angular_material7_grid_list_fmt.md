# Angular Material 7 - 网格列表

`<mat-grid-list>` 是一个 Angular 指令，用于创建二维视图，将单元格排列成基于网格的布局。

在本章中，我们将展示使用 Angular Material 绘制网格列表控件所需的配置。

## 创建角度应用程序

按照以下步骤更新我们在 *Angular 6 - 项目设置* 章节中创建的 Angular 应用程序：

| 步 | 描述 |
| --- | --- |
| 1 | 创建一个名为 `materialApp` 的项目，如 *Angular 6 - 项目设置* 一章中所述。 |
| 2 | 修改 `app.module.ts`、`app.component.ts`、`app.component.css` 和 `app.component.html`，如下所述。保持其余文件不变。 |
| 3 | 编译并运行应用程序以验证实现逻辑的结果。 |

以下是修改后的模块描述符 `app.module.ts` 的内容。

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';
import {BrowserAnimationsModule} from '@angular/platform-browser/animations';
import {MatGridListModule} from '@angular/material'
import {FormsModule, ReactiveFormsModule} from '@angular/forms';
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      MatGridListModule,
      FormsModule,
      ReactiveFormsModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

以下是修改后的 CSS 文件 `app.component.css` 的内容。

```css
mat-grid-tile {
   background: lightblue;
}
```

以下是修改后的 HTML 主机文件 `app.component.html` 的内容。

```html
<mat-grid-list cols = "4" rowHeight = "100px">
   <mat-grid-tile 
   [colspan] = "3"
   [rowspan] = "1">1
   </mat-grid-tile>
   <mat-grid-tile 
   [colspan] = "1"
   [rowspan] = "2">2
   </mat-grid-tile>
   <mat-grid-tile 
   [colspan] = "1"
   [rowspan] = "1">3
   </mat-grid-tile>
   <mat-grid-tile 
   [colspan] = "2"
   [rowspan] = "1">4
   </mat-grid-tile>
</mat-grid-list>
```

## 结果

验证结果。

![网格列表](img/f7482daab1bcd930bae4de92b54c9e09.png)

### 细节

*   首先，我们使用 `mat-grid-list` 创建网格列表。
*   然后，我们使用 `mat-grid-tile` 添加内容。