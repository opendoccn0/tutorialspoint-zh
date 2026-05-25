# Angular 2 - 架构

以下屏幕截图显示了 Angular 2 应用程序的剖析。每个应用程序都由组件组成。每个组件都是应用程序功能的逻辑边界。您需要具有分层服务，用于跨组件共享功能。

![解剖学](img/7795b99f76bbd93250f29d55ea67703b.png)

## 组件剖析

以下是组件的剖析。一个组件包括：

*   **类** - 这就像由属性和方法组成的 C++ 或 Java 类。
*   **元数据** - 用于装饰类并扩展类的功能。
*   **模板** - 用于定义应用程序中显示的 HTML 视图。

![成分](img/01c6b97d5b2c7c9d6f3c6c7b2327b0e0.png)

以下是一个组件的示例。

```typescript
import { Component } from '@angular/core';

@Component ({ 
   selector: 'my-app', 
   templateUrl: 'app/app.component.html' 
})

export class AppComponent { 
   appTitle: string = 'Welcome';
}
```

## 应用程序模块

每个应用程序都由模块组成。每个 Angular 2 应用程序都需要有一个 Angular 根模块。每个 Angular Root 模块都可以有多个组件来分离功能。

![功能性](img/d92dec9b5533ea93689ada1182eccd0f.png)

以下是根模块的示例。

```typescript
import { NgModule }      from '@angular/core'; 
import { BrowserModule } from '@angular/platform-browser'; 
import { AppComponent }  from './app.component';

@NgModule ({ 
   imports:      [ BrowserModule ], 
   declarations: [ AppComponent ], 
   bootstrap:    [ AppComponent ] 
}) 
export class AppModule { }
```

## 功能模块

每个应用程序都由功能模块组成，其中每个模块都有应用程序的单独功能。每个 Angular 功能模块都可以有多个组件来分离功能。

![每个应用程序](img/389f34f8d708056b71feacf4e17363a5.png)