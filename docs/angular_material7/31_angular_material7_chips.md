# 角材料 7 - 芯片

* * *

<mat-chip-list>是一个 Angular 指令，用于将值列表作为芯片**。**

在本章中，我们将展示使用 Angular Material 绘制芯片控件所需的配置。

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
import {MatChipsModule} from '@angular/material'
import {FormsModule, ReactiveFormsModule} from '@angular/forms';
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      MatChipsModule,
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
<mat-chip-list>
   <mat-chip>One</mat-chip>
   <mat-chip>Two</mat-chip>
   <mat-chip color = "primary" selected>Tree</mat-chip>
   <mat-chip color = "accent" selected>Four</mat-chip>
</mat-chip-list>

```

## 结果

验证结果。

![薯片](img/37e60f578b18ae0698bc8a2ebe54d77a.png)

## 细节

*   首先，我们使用 mat-chip-list 创建芯片列表。
*   然后，我们使用 mat-chip 将芯片添加到每个芯片列表中。