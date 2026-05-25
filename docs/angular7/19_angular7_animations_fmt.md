# Angular7 - 动画

---

动画在 html 元素之间添加了大量交互。Angular 2 提供了动画功能，从 Angular 4 开始，动画不再是 `@angular/core` 库的一部分，而是一个单独的包，需要在 `app.module.ts` 中导入。

首先，我们需要使用以下代码行导入库：

```typescript
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
```

`BrowserAnimationsModule` 需要添加到 `app.module.ts` 中的导入数组中，如下所示：

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppRoutingModule, RoutingComponent } from './app-routing.module';
import { AppComponent } from './app.component';
import { NewCmpComponent } from './new-cmp/new-cmp.component';
import { ChangeTextDirective } from './change-text.directive';
import { SqrtPipe } from './app.sqrt';
import { MyserviceService } from './myservice.service';
import { HttpClientModule } from '@angular/common/http';
import { ScrollDispatchModule } from '@angular/cdk/scrolling';
import { DragDropModule } from '@angular/cdk/drag-drop';
import { ReactiveFormsModule } from '@angular/forms';
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';

@NgModule({
   declarations: [
      SqrtPipe,
      AppComponent,
      NewCmpComponent,
      ChangeTextDirective,
      RoutingComponent
   ],
   imports: [
      BrowserModule,
      AppRoutingModule,
      HttpClientModule,
      ScrollDispatchModule,
      DragDropModule,
      ReactiveFormsModule,
      BrowserAnimationsModule
   ],
   providers: [MyserviceService],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

在 `app.component.html` 中，我们添加了要进行动画处理的 html 元素。

```html
<div>
   <button (click)="animate()">Click Me</button>
   <div [@myanimation]="state" class="rotate">
      <img src="assets/images/img.png" width="100" height="100">
   </div>
</div>
```

对于主 `div`，我们添加了一个按钮和一个带有图像的 `div`。有一个单击事件，将调用 `animate` 函数。对于 `div`，添加了 `@myanimation` 指令并给出 `state` 值。

现在让我们看看定义动画的 `app.component.ts`。

```typescript
import { Component } from '@angular/core';
import { FormGroup, FormControl, Validators} from '@angular/forms';
import { trigger, state, style, transition, animate } from '@angular/animations';

@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css'],
   styles:[`
      div {
         margin: 0 auto;
         text-align: center;
         width:200px;
      }
      .rotate {
         width:100px;
         height:100px;
         border:solid 1px red;
      }
   `],
   animations: [
      trigger('myanimation',[
         state('smaller',style({
            transform : 'translateY(100px)'
         })),
         state('larger',style({
            transform : 'translateY(0px)'
         })),
         transition('smaller <=> larger',animate('300ms ease-in'))
      ])
   ]
})
export class AppComponent {
   state: string = "smaller";
   animate() {
      this.state= this.state == 'larger' ? 'smaller' : 'larger';
   }
}
```

我们必须导入要在 `.ts` 文件中使用的动画函数，如上所示。

```typescript
import { trigger, state, style, transition, animate } from '@angular/animations';
```

在这里，我们从 `@angular/animations` 导入了 `trigger`、`state`、`style`、`transition` 和 `animate`。

现在，我们将动画属性添加到 `@Component()` 装饰器：

```typescript
animations: [
   trigger('myanimation',[
      state('smaller',style({
         transform : 'translateY(100px)' })),
      state('larger',style({
         transform : 'translateY(0px)' })),
         transition('smaller <=> larger',animate('300ms ease-in'))
   ])
]
```

`trigger` 定义动画的开始。它的第一个参数是动画的名称，该名称将赋予需要应用动画的 html 标签。第二个参数是我们导入的函数 - `state`、`transition` 等。

`state` 函数涉及动画步骤，元素将在这些动画步骤之间进行转换。现在我们已经定义了两个状态，`smaller` 和 `larger`。对于 `smaller` 的状态，我们给出了样式 `transform: translateY(100px)` 和 `transform: translateY(100px)`。

`transition` 函数向 html 元素添加动画。第一个参数接受开始和结束状态，第二个参数接受 `animate` 函数。`animate` 函数允许您定义过渡的长度、延迟和难易程度。

现在让我们查看 `.html` 文件以了解 `transition` 函数是如何工作的：

```html
<div>
   <button (click)="animate()">Click Me</button>
   <div [@myanimation]="state" class="rotate">
      <img src="assets/images/img.png" width="100" height="100">
   </div>
</div>
```

`@Component` 指令中添加了一个 `style` 属性，它使 `div` 居中对齐。让我们考虑以下示例来理解相同的内容：

```typescript
styles:[`
   div{
      margin: 0 auto;
      text-align: center;
      width:200px;
   }
   .rotate{
      width:100px;
      height:100px;
      border:solid 1px red;
   }
`],
```

这里，特殊字符 `` [`] `` 用于向 html 元素添加样式（如果有）。对于 `div`，我们给出了 `app.component.ts` 文件中定义的动画名称。

单击按钮时，它会调用 `animate` 函数，该函数在 `app.component.ts` 文件中定义如下：

```typescript
export class AppComponent {
   state: string = "smaller";
   animate() {
      this.state = this.state == 'larger'? 'smaller' : 'larger';
   }
}
```

`state` 变量被定义并被赋予 `smaller` 的默认值。`animate` 函数会在单击时更改状态。如果状态 `larger`，则转换为 `smaller`；如果 `smaller`，它将转换为 `larger`。

浏览器 (`http://localhost:4200/`) 中的输出如下所示：

![点我](img/0383bc15b85228cc3a50e890848677a6.png)

单击 **“Click Me”** 按钮后，图像的位置将发生变化，如下图所示：

![点我位置](img/ef0fdc47a2e3bce0bd1e8004f9403981.png)

`transform` 函数应用于 y 方向，当我们单击 Click Me 按钮时，y 方向从 0 变为 100px。图像存储在 `assets/images` 文件夹中。