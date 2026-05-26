# Ngx-Bootstrap - 评级

***

ngx-bootstrap 评级组件提供了一个可配置的评级组件，默认为星形栏。

## 评级组件

### 选择器

*   评分

### 输入

*   `customTemplate` - `TemplateRef<any>`，图标的自定义模板。
*   `最大` - 数量，数量 图标数量，默认：5。
*   `readonly` - 布尔值，如果为 `true`，则不会对任何用户事件做出反应。
*   `标题` - `字符串[]`，图标标题数组，默认值：`([1, 2, 3, 4, 5])`。

### 输出

*   `onHover` - 当选择图标时触发，`$event:number` 等于所选的评级。
*   `onLeave` - 选择图标时触发，`$event:number` 等于之前的评级值。

## 例子

由于我们要使用评级，因此我们必须更新[ngx-bootstrap ProgressBar](/ngx_bootstrap/ngx_bootstrap_progressbar.htm)章节中使用的 `app.module.ts` 以使用`RatingModule`、`RatingConfig`。

更新 `app.module.ts` 以使用 `RatingModule` 和 `RatingConfig`。

*应用程序模块.ts*

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
import { AppComponent } from './app.component';
import { TestComponent } from './test/test.component';
import { AccordionModule } from 'ngx-bootstrap/accordion';
import { AlertModule,AlertConfig } from 'ngx-bootstrap/alert';
import { ButtonsModule } from 'ngx-bootstrap/buttons';
import { FormsModule } from '@angular/forms';
import { CarouselModule } from 'ngx-bootstrap/carousel';
import { CollapseModule } from 'ngx-bootstrap/collapse';
import { BsDatepickerModule, BsDatepickerConfig } from 'ngx-bootstrap/datepicker';
import { BsDropdownModule,BsDropdownConfig } from 'ngx-bootstrap/dropdown';
import { PaginationModule,PaginationConfig } from 'ngx-bootstrap/pagination';
import { PopoverModule, PopoverConfig } from 'ngx-bootstrap/popover';
import { ProgressbarModule,ProgressbarConfig } from 'ngx-bootstrap/progressbar';
import { RatingModule, RatingConfig } from 'ngx-bootstrap/rating';

@NgModule({
   declarations: [
      AppComponent,
      TestComponent
   ],
   imports: [
      BrowserAnimationsModule,
      BrowserModule,
      AccordionModule,
      AlertModule,
      ButtonsModule,
      FormsModule,
      CarouselModule,
      CollapseModule,
      BsDatepickerModule.forRoot(),
      BsDropdownModule,
      ModalModule,
      PaginationModule,
      PopoverModule,
      ProgressbarModule,
      RatingModule
   ],
   providers: [AlertConfig, 
      BsDatepickerConfig, 
      BsDropdownConfig,
      BsModalService,
      PaginationConfig,
      ProgressbarConfig,
      RatingConfig],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

更新 `test.component.html` 以使用评级。

*测试.component.html*

```html
<rating [(ngModel)]="value" 
   [max]="max" 
   [readonly]="false" 
   [titles]="['one','two','three','four']"></rating>
```

更新 `test.component.ts` 中相应的变量和方法。

*测试组件.ts*

```typescript
import { Component, OnInit } from '@angular/core';

@Component({
   selector: 'app-test',
   templateUrl: './test.component.html',
   styleUrls: ['./test.component.css']
})
export class TestComponent implements OnInit {
   max: number = 10;
   value: number = 5;
   constructor() {}
   ngOnInit(): void {
   } 
}
```

## 构建和服务

运行以下命令启动角度服务器。

```bash
ng serve
```

服务器启动并运行后。打开http://localhost:4200。单击“打开模式”按钮并验证以下输出。

![评分](img/2d0816a4139124ba78dc90273a6f8a5d.png)