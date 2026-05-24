# Angular Material 7 - 图标

* * *

<mat-icon>是一个 Angular 指令，用于添加具有材质样式的基于矢量/svg 的图标**。**

在本章中，我们将展示使用 Angular Material 绘制图标控件所需的配置。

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
import {MatIconModule} from '@angular/material'
import {FormsModule, ReactiveFormsModule} from '@angular/forms';
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      MatIconModule,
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
<mat-icon>home</mat-icon>

```

## 结果

验证结果。

![图标](img/e41525b7da7d2e2450a1fca554a13f46.png)

## 细节

*   在这里，我们使用 mat-icon 创建了主页图标。我们正在使用谷歌材料图标。