# Angular 材质 7 - 列表

* * *

<mat-list>是一个 Angular 指令，用于创建一个容器来携带和格式化一系列项目**。**

在本章中，我们将展示使用 Angular Material 绘制列表控件所需的配置。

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
import {MatListModule} from '@angular/material'
import {FormsModule, ReactiveFormsModule} from '@angular/forms';
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      MatListModule,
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
<mat-list role = "list">
   <mat-list-item role = "listitem">One</mat-list-item>
   <mat-list-item role = "listitem">Two</mat-list-item>
   <mat-list-item role = "listitem">Three</mat-list-item>
</mat-list>

```

## 结果

验证结果。

![列表](img/9349671d9421619218c7f9db02906c6b.png)

## 细节

*   首先，我们使用 mat-list 创建列表。
*   然后，我们使用 mat-list-item 添加内容。