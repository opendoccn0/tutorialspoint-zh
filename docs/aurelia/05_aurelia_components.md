# Aurelia - 组件

* * *

组件是 Aurelia 框架的主要构建块。在本章中，您将学习如何创建简单的组件。

## 简单组件

正如上一章已经讨论的，每个组件都包含用**JavaScript**编写的**视图模型**和用**HTML编写的****视图**。您可以看到以下**视图模型**定义。这是一个**ES6**示例，但您也可以使用**TypeScript**。

 ******### 应用程序.js

```
export class MyComponent {
   header = "This is Header";
   content = "This is content";
}

```

我们可以将我们的值绑定到视图，如以下示例所示。**${header}**语法将绑定**MyComponent**中定义的**标头**值。同样的概念也适用于**内容**。

 ****### 应用程序.html

```
<template>
   <h1>${header}</h1>
   <p>${content}</p>
</template>

```

上面的代码将产生以下输出。

![Aurelia 组件简单](img/c12bb0a7ab0938f19ca9556b1d6bf28a.png)

## 组件功能

如果您想在用户单击按钮时更新页眉和页脚，可以使用以下示例。这次我们在**EC6类构造函数中定义****页眉**和**页脚**。

 **### 应用程序.js

```
export class App{  
   constructor() {
      this.header = 'This is Header';
      this.content = 'This is content';
   }
   updateContent() {
      this.header = 'This is NEW header...'
      this.content = 'This is NEW content...';
   }
}

```

我们可以添加**click.delegate()将****updateContent()**函数与按钮连接起来。我们将在后续章节中详细介绍这一点。

### 应用程序.html

```
<template>
   <h1>${header}</h1>
   <p>${content}</p>
   <button click.delegate = "updateContent()">Update Content</button>
</template>

```

单击该按钮时，标题和内容将更新。

![Aurelia 成分法](img/f8779f6b4afb3cd91b544131aecebc5f.png)************