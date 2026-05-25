# Angular 8 - 动画

动画为 Web 应用程序提供了令人耳目一新的外观和丰富的用户交互。在 HTML 中，动画基本上是 HTML 元素在特定时间段内从一种 CSS 样式转换为另一种 CSS 样式的过程。例如，可以通过改变图像元素的宽度和高度来放大图像元素。

如果图像的宽度和高度在一段时间内（例如10秒）从初始值逐步改变到最终值，那么我们就得到了动画效果。因此，动画的范围取决于 CSS 提供的用于设置 HTML 元素样式的功能/属性。

Angular 提供了一个单独的模块 `BrowserAnimationModule` 来执行动画。`BrowserAnimationModule` 提供了一种简单明了的动画制作方法。

## 配置动画模块

本章让我们学习如何配置动画模块。

按照下面提到的步骤在应用程序中配置动画模块 `BrowserAnimationModule`。

在 `AppModule` 中导入 `BrowserAnimationModule`。

```typescript
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
@NgModule({
   imports: [
      BrowserModule,
      BrowserAnimationsModule
   ],
   declarations: [ ],
   bootstrap: [ ]
})
export class AppModule { }
```

在相关组件中导入动画功能。

```typescript
import { state, style, transition, animate, trigger } from '@angular/animations'
```

在相关组件中添加动画元数据属性。

```typescript
@Component({
   animations: [
      // animation functionality goes here
   ]
})
export class MyAnimationComponent
```

## 概念

在 Angular 中，我们要做动画需要了解五个核心概念及其关系。

### 状态

状态指的是组件的具体状态。一个组件可以有多个定义的状态。状态是使用 `state()` 方法创建的。`state()` 方法有两个参数。

*   `name` - 状态的唯一名称。
*   `style` - 使用 `style()` 方法定义的状态样式。

```typescript
animations: [
   ...
   state('start', style( { width: 200px; } ))
   ...
]
```

这里，`start` 是状态的名称。

### 风格

样式是指在特定状态下应用的 CSS 样式。`style()` 方法用于设置组件特定状态的样式。它使用 CSS 属性并且可以有多个项目。

```typescript
animations: [
   ...
   state('start', style( { width: 200px; opacity: 1 } ))
   ...
]
```

这里，`start` 状态定义了两个 CSS 属性，`width` 值为 200px，`opacity` 值为 1。

### 过渡

过渡是指从一种状态到另一种状态的过渡。动画可以有多个过渡。每个转换都是使用 `transition()` 函数定义的。`transition()` 有两个参数。

*   指定两个过渡状态之间的方向。例如 `start => end` 表示初始状态为 `start`，最终状态为 `end`。实际上，它是一个功能丰富的表达方式。
*   使用 `animate()` 函数指定动画详细信息。

```typescript
animations: [
   ...
   transition('start => end', [
      animate('1s')
   ])
   ...
]
```

这里，`transition()` 函数定义了从开始状态到结束状态的转换，动画在 `animate()` 方法中定义。

### 动画

动画定义了从一种状态到另一种状态的转换方式。`animate()` 函数用于设置动画细节。`animate()` 采用以下表达式形式的单个参数：

```
duration delay easing
```

*   `duration` - 指过渡的持续时间。表示为 `1s`、`100ms` 等。
*   `delay` - 指开始转换的延迟时间。它的表达方式类似于 `duration`。
*   `easing` - 指如何在给定的时间内加速/减速过渡。

### 触发器

每个动画都需要一个触发器来启动动画。`trigger()` 方法用于将状态、样式、过渡和动画等所有动画信息设置在一个地方，并为其指定一个唯一的名称。唯一的名称进一步用于触发动画。

```typescript
animations: [
   trigger('enlarge', [
      state('start', style({
         height: '200px',
      })),
      state('end', style({
         height: '500px',
      })),
      transition('start => end', [
         animate('1s')
      ]),
      transition('end => start', [
         animate('0.5s')
      ])
   ]),
]
```

在这里，`enlarge` 是给特定动画的唯一名称。它有两种状态和相关样式。它有两个过渡，一个是从开始到结束，另一个是从结束到开始。结束到开始状态执行与动画相反的操作。

触发器可以附加到以下指定的元素：

```html
<div [@triggerName]="expression">...</div>;
```

例如，

```html
<img [@enlarge]="isEnlarge ? 'end' : 'start'">...</img>;
```

这里，

*   `@enlarge` - 触发器设置为图像标签并附加到表达式。
*   如果 `isEnlarge` 值更改为 `true`，则将设置 `end` 状态并触发 `start => end` 转换。
*   如果 `isEnlarge` 值更改为 `false`，则将设置 `start` 状态并触发 `end => start` 转换。

### 简单的动画示例

让我们编写一个新的 Angular 应用程序，通过放大具有动画效果的图像来更好地理解动画概念。

打开命令提示符并创建新的角度应用程序。

```bash
cd /go/to/workspace
ng new animation-app
cd animation-app
```

在 `AppModule` (`src/app/app.module.ts`) 中配置 `BrowserAnimationModule`。

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core'
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
import { AppComponent } from './app.component';
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

打开 `AppComponent` (`src/app/app.component.ts`) 并导入必要的动画函数。

```typescript
import { state, style, transition, animate, trigger } from '@angular/animations';
```

添加动画功能，在图像放大/缩小过程中为图像添加动画效果。

```typescript
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css'],
   animations: [
      trigger('enlarge', [
         state('start', style({
            height: '150px'
         })),
         state('end', style({
            height: '250px'
         })),
         transition('start => end', [
            animate('1s 2s')
         ]),
         transition('end => start', [
            animate('1s 2s')
         ])
      ])
   ]
})
```

打开 `AppComponent` 模板 `src/app/app.component.html` 并删除示例代码。然后，包括一个带有应用程序标题的标题、图像和一个放大/缩小图像的按钮。

```html
<h1>{{ title }}</h1>
<img src="assets/puppy.jpeg" style="height: 200px" /> <br />
<button>{{ this.buttonText }}</button>
```

编写一个函数来改变动画表达式。

```typescript
export class AppComponent {
   title = 'Animation Application';
   isEnlarge: boolean = false;
   buttonText: string = "Enlarge";
   triggerAnimation() {
      this.isEnlarge = !this.isEnlarge;
      if(this.isEnlarge)
         this.buttonText = "Shrink";
      else
         this.buttonText = "Enlarge";
   }
}
```

将动画附加到图像标签中。另外，附加按钮的单击事件。

```html
<h1>{{ title }}</h1>
<img [@enlarge]="isEnlarge ? 'end' : 'start'" src="assets/puppy.jpeg" style="height: 200px" />
<br />
<button (click)='triggerAnimation()'>{{ this.buttonText }}</button>
```

完整的 `AppComponent` 代码如下：

```typescript
import { Component } from '@angular/core';
import { state, style, transition, animate, trigger } from '@angular/animations';

@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css'],
   animations: [
      trigger('enlarge', [
         state('start', style({
            height: '150px'
         })),
         state('end', style({
            height: '250px'
         })),
         transition('start => end', [
            animate('1s 2s')
         ]),
         transition('end => start', [
            animate('1s 2s')
         ])
      ])
   ]
})
export class AppComponent {
   title = 'Animation Application';
   isEnlarge: boolean = false;
   buttonText: string = "Enlarge";

   triggerAnimation() {
      this.isEnlarge = !this.isEnlarge;

      if(this.isEnlarge)
         this.buttonText = "Shrink";
      else
         this.buttonText = "Enlarge";
   }
}
```

完整的 `AppComponent` 模板代码如下：

```html
<h1>{{ title }}</h1>
<img [@enlarge]="isEnlarge ? 'end' : 'start'" src="assets/puppy.jpeg" style="height: 200px" />
<br />
<button (click)='triggerAnimation()'>{{ this.buttonText }}</button>
```

使用以下命令运行应用程序：

```bash
ng serve
```

单击放大按钮，将用动画放大图像。结果如下所示：

![应用程序组件](img/006041dd96c0976e07d4922e73111b3a.png)

再次单击该按钮可将其缩小。结果如下所示：

![收缩](img/de4bfd6ded230195eb0dd856054cf94c.png)