# WebGL 教程

![WebGL 教程](img/e10271dbac838408bc429e878205034d.png)

---

WebGL（Web 图形库）是 Web 上 3D 图形的新标准，专为渲染 2D 图形和交互式 3D 图形而设计。本教程首先对 WebGL、OpenGL 和 HTML-5 的 Canvas 元素进行基本介绍，然后是一个示例应用程序。本教程包含编写基本 WebGL 应用程序所需的所有步骤的专门章节。它还包含解释如何使用 WebGL 进行仿射变换（例如平移、旋转和缩放）的章节。

## 观众

本教程对于所有想要学习 WebGL 编程基础知识的读者来说非常有用。

## 先决条件

这是一个基础教程，具有 JavaScript 或 HTML-5 编程基础知识的人可以轻松理解此处解释的概念。但是，如果您事先接触过 OpenGL 语言和与 3D 图形相关的矩阵运算，将会有所帮助。

```javascript
// 假设的代码示例，如果存在
var canvas = document.getElementById('glCanvas');
var gl = canvas.getContext('webgl');
```