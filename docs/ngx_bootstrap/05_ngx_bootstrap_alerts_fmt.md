# Ngx-Bootstrap - 警报

***

警报为典型的用户操作（如信息、错误）提供上下文消息，并提供可用且灵活的警报消息。

## 警报组件

显示可折叠的内容面板，以便在有限的空间内呈现信息。

### 选择器

*   `alert`, `bs-alert`

### 输入

*   `dismissible` - 布尔值，如果设置，则显示内联“关闭”按钮，默认值：`false`
*   `dismissOnTimeout` - `string | number`，以毫秒为单位的数字，之后警报将关闭
*   `isOpen` - 布尔值，警报是否可见，默认值：`true`
*   `type` - 字符串，警报类型。提供四个引导程序支持的上下文类之一：`success`、`info`、`warning`和`danger`，默认值：`warning`

### 输出

*   `onClose` - 该事件在调用`close`实例方法后立即触发，`$event`是`Alert`组件的实例。
*   `onClosed` - 当警报关闭时触发此事件，`$event`是`Alert`组件的实例

## 警报配置

### 特性

*   `dismissible` - 布尔值，默认情况下警报是否可关闭，默认值：`false`
*   `dismissOnTimeout` - 数字，警报解除前的默认时间，默认值：`undefined`
*   `type` - 字符串，默认警报类型，默认：`warning`

## 例子

由于我们要使用警报，我们必须更新[ngx-bootstrap Accordion](/ngx_bootstrap/ngx_bootstrap_accordion.htm)章节中使用的`app.module.ts`以使用`AlertModule`和`AlertConfig`。

更新`app.module.ts`以使用`AlertModule`和`AlertConfig`。

*app.module.ts*

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
import { AppComponent } from './app.component';
import { TestComponent } from './test/test.component';
import { AccordionModule } from 'ngx-bootstrap/accordion';
import { AlertModule, AlertConfig } from 'ngx-bootstrap/alert';
@NgModule({
   declarations: [
      AppComponent,
      TestComponent
   ],
   imports: [
      BrowserAnimationsModule,
      BrowserModule,
      AccordionModule,
      AlertModule
   ],
   providers: [AlertConfig],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

更新`test.component.html`以使用警报。

*test.component.html*

```html
<alert type="success" 
   [dismissible]="dismissible"
   [isOpen]="open"
   (onClosed)="log($event)"
   [dismissOnTimeout]="timeout">
   <h4 class="alert-heading">Well done!</h4>
   <p>Success Message</p>
</alert>
<alert type="info">
   <strong>Heads up!</strong> Info
</alert>
<alert type="warning">
   <strong>Warning!</strong> Warning
</alert>
<alert type="danger">
   <strong>Oh snap!</strong> Error
</alert>
```

更新`test.component.ts`中相应的变量和方法。

*test.component.ts*

```typescript
import { Component, OnInit } from '@angular/core';
@Component({
   selector: 'app-test',
   templateUrl: './test.component.html',
   styleUrls: ['./test.component.css']
})
export class TestComponent implements OnInit {
   open: boolean = true;
   dismissible: boolean = true;
   timeout: number = 10000;
   constructor() { }

   ngOnInit(): void {
   }
   log(alert){
      console.log('alert message closed');
   }
}
```

## 构建和服务

运行以下命令启动角度服务器。

```bash
ng serve
```

服务器启动并运行后。打开`http://localhost:4200`并验证以下输出。

![警报](img/1ae2ecfef0e2c71791b84e01bd3b71df.png)