# Angular 4 - 模块

Angular 中的模块是指可以对与应用程序相关的组件、指令、管道和服务进行分组的地方。

如果您正在开发一个网站，页眉、页脚、左侧、中心和右侧部分将成为模块的一部分。

要定义模块，我们可以使用`NgModule`。当您使用`Angular-CLI`命令创建新项目时，默认情况下会在`app.module.ts`文件中创建`ngmodule`，如下所示：

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';

@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})

export class AppModule { }
```

`NgModule`需要按如下方式导入：

```typescript
import { NgModule } from '@angular/core';
```

`ngmodule`的结构如下所示：

```typescript
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
```

它以`@NgModule`开头，包含一个具有`declarations`、`imports`、`providers`和`bootstrap`的对象。

### 声明

它是创建的组件数组。如果创建任何新组件，它将首先被导入，并且引用将包含在`declarations`中，如下所示：

```typescript
declarations: [
   AppComponent,
   NewCmpComponent
]
```

### 导入

它是应用程序中需要使用的模块数组。它也可以被`declarations`数组中的组件使用。例如，现在在`@NgModule`中我们看到导入的`BrowserModule`。如果您的应用程序需要表单，您可以包含该模块，如下所示：

```typescript
import { FormsModule } from '@angular/forms';
```

`@NgModule`中的`imports`将如下所示：

```typescript
imports: [
   BrowserModule,
   FormsModule
]
```

### 提供商

这将包括创建的服务。

### 引导程序

这包括用于启动执行的主应用程序组件。