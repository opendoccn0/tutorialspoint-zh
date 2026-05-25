# Angular Material 7 - 表单字段

`<mat-form-field>` 是一个 Angular 指令，用于创建表单控件的包装器，并用于应用下划线、标签、提示等文本样式。

以下 Angular 组件可以在 `<mat-form-field>` 中使用。

*   `<input matNativeControl>`
*   `<textarea matNativeControl>`
*   `<select matNativeControl>`
*   `<mat-select>`
*   `<mat-chip-list>`

在本章中，我们将展示在 Angular Material 中使用 `mat-form-field` 控件所需的配置。

## 创建 Angular 应用程序

按照以下步骤更新我们在 *Angular 6 - 项目设置* 章节中创建的 Angular 应用程序 -

| 步骤 | 描述 |
| :--- | :--- |
| 1 | 创建一个名为 `materialApp` 的项目，如 *Angular 6 - 项目设置* 一章中所述。 |
| 2 | 修改 `app.module.ts`、`app.component.ts`、`app.component.css` 和 `app.component.html`，如下所述。保持其余文件不变。 |
| 3 | 编译并运行应用程序以验证实现逻辑的结果。 |

以下是修改后的模块描述符 `app.module.ts` 的内容。

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';
import {BrowserAnimationsModule} from '@angular/platform-browser/animations';
import {MatInputModule,MatOptionModule, MatSelectModule, MatIconModule} from '@angular/material'
import {FormsModule, ReactiveFormsModule} from '@angular/forms';
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      MatInputModule,MatOptionModule, MatSelectModule, MatIconModule,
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
.tp-container {
   display: flex;
   flex-direction: column;
}
.tp-container > * {
   width: 100%;
}
```

以下是修改后的 HTML 主机文件 `app.component.html` 的内容。

```html
<div class = "tp-container">
   <mat-form-field appearance = "standard">
      <input matInput placeholder = "Input">
      <mat-icon matSuffix>sentiment_very_satisfied</mat-icon>
      <mat-hint>Sample Hint</mat-hint>
   </mat-form-field>
   <mat-form-field appearance = "fill">
      <textarea matInput placeholder = "Textarea"></textarea>
   </mat-form-field>
   <mat-form-field appearance = "outline">
      <mat-select placeholder = "Select">
         <mat-option value = "A">A</mat-option>
         <mat-option value = "B">B</mat-option>
         <mat-option value = "C">C</mat-option>      
      </mat-select>
   </mat-form-field>
</div>
```

## 结果

验证结果。

![表单字段](img/fa56fc9bf9db77e80578f1a566c31d6c.png)

## 细节

*   首先，我们使用 `mat-form-field` 包装器创建了一个表单字段。我们使用 `appearance` 属性更改了表单字段的外观。
*   然后，将表单控件添加到表单字段。