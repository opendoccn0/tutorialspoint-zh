# 角度材质 7 - SideNav

`<mat-sidenav>`是一个 Angular 指令，用于创建具有材料设计样式和动画功能的侧面导航栏和主内容面板。

*   `<mat-sidenav-container>` - 表示主容器。
*   `<mat-sidenav-content>` - 表示内容面板。
*   `<mat-sidenav>` - 代表侧面板。

在本章中，我们将展示使用 Angular Material 绘制侧导航控件所需的配置。

## 创建角度应用程序

按照以下步骤更新我们在*Angular 6 - 项目设置*章节中创建的 Angular 应用程序 -

| 步 | 描述 |
| --- | --- |
| 1 | 创建一个名为*materialApp*的项目，如*Angular 6 - 项目设置*一章中所述。 |
| 2 | 修改`app.module.ts`、`app.component.ts`、`app.component.css`和`app.component.html`，如下所述。保持其余文件不变。 |
| 3 | 编译并运行应用程序以验证实现逻辑的结果。 |

以下是修改后的模块描述符`app.module.ts`的内容。

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';
import {BrowserAnimationsModule} from '@angular/platform-browser/animations';
import {MatSidenavModule} from '@angular/material'
import {FormsModule, ReactiveFormsModule} from '@angular/forms';
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      MatSidenavModule,
      FormsModule,
      ReactiveFormsModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

以下是修改后的 CSS 文件`app.component.css`的内容。

```css
.tp-container {
   position: absolute;
   top: 0;
   bottom: 0;
   left: 0;
   right: 0;
   background: #eee;
}
.tp-section {
   display: flex;
   align-content: center;
   align-items: center;
   height: 60px;
   width:100px;   
}
```

以下是修改后的 HTML 主机文件`app.component.html`的内容。

```html
<mat-sidenav-container class = "tp-container">
   <mat-sidenav mode = "side" opened>
      <section class = "tp-section">
         <span>File</span>
      </section>
      <section class = "tp-section">
         <span>Edit</span>
      </section>
   </mat-sidenav>
   <mat-sidenav-content>Main content</mat-sidenav-content>
</mat-sidenav-container>
```

## 结果

验证结果。

![侧导航](img/876e4192eacb03297ca0f35db81d2dfb.png)

## 细节

*   首先，我们创建了一个跨越整个页面的主容器。
*   然后使用`mat-sidenav`创建侧面导航，并使用`mat-sidenav-content`创建内容面板。