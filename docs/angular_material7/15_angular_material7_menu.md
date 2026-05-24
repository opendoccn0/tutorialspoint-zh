# Angular 材质 7 - 菜单

* * *

<mat-menu>是一个 Angular 指令，用于创建菜单并将其附加到具有材料设计样式和动画功能的控件**。**

在本章中，我们将展示使用 Angular Material 绘制菜单控件所需的配置。

## 创建角度应用程序

按照以下步骤更新我们在*Angular 6 - 项目设置*章节中创建的 Angular 应用程序 -

| 步 | 描述 |
| 1 | 创建一个名为*materialApp的项目，如**Angular 6 - 项目设置*一章中所述。 |
| 2 | 修改*app.module.ts*、*app.component.ts*、*app.component.css*和*app.component.html*，如下所述。保持其余文件不变。 |
| 3 | 编译并运行应用程序以验证实现逻辑的结果。 |

**以下是修改后的模块描述符app.module.ts**的内容。

```
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';
import {BrowserAnimationsModule} from '@angular/platform-browser/animations';
import {MatMenuModule, MatButtonModule} from '@angular/material'
import {FormsModule, ReactiveFormsModule} from '@angular/forms';
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      MatMenuModule, MatButtonModule,
      FormsModule,
      ReactiveFormsModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
export class AppModule { }

```

**以下是修改后的 HTML 主机文件app.component.html**的内容。

```
<button mat-button [matMenuTriggerFor] = "menu">File</button>
<mat-menu #menu = "matMenu">
   <button mat-menu-item>New</button>
   <button mat-menu-item>Open</button>
   <button mat-menu-item [matMenuTriggerFor] = "recent">Recent</button>
</mat-menu>
<mat-menu #recent = "matMenu">
   <button mat-menu-item>File 1</button>
   <button mat-menu-item>File 2</button>
</mat-menu>

```

## 结果

验证结果。

![菜单](img/cd8f83a51979f97a792d22f9bd41246c.png)

## 细节

*   首先，我们使用 mat-menu 创建了两个菜单，并使用 matMenuTriggerFor 将它们绑定到按钮。

*   matMenuTriggerFor 通过菜单标识符来附加菜单。