# BabelJS - Babel Polyfill

Babel Polyfill 添加了对 Web 浏览器不可用功能的支持。Babel 将代码从最近的 ecma 版本编译为我们想要的版本。它根据预设更改语法，但不能对使用的对象或方法执行任何操作。为了向后兼容，我们必须使用 polyfill 来实现这些功能。

## 可进行多填充的功能

以下是在旧版浏览器中使用时需要 polyfill 支持的功能列表 -

*   承诺
*   地图
*   放
*   象征
*   弱图
*   弱集
*   `Array.from`、`Array.includes`、`Array.of`、`Array#find`、`Array.buffer`、`Array#findIndex`
*   `Object.assign`、`Object.entries`、`Object.values`

我们将创建项目设置并查看 babel polyfill 的工作原理。

### 命令

```
npm init
```

我们现在将安装 babel 所需的软件包。

### babel 6 的软件包

```
npm install babel-cli babel-core babel-preset-es2015 --save-dev
```

### babel 7 的软件包

```
npm install @babel/cli @babel/core @babel/preset-env --save-dev
```

这是最终的 `package.json` -

![最终包Json](img/829e67803c3d37e9894b9a418c07f350.png)

我们还将 `es2015` 添加到预设中，因为我们要将代码编译为 `es5`。

`.babelrc` 用于 babel 6

![巴别尔克](img/909227fbdb8004666453df67042555ce.png)

`.babelrc` 为 babel 7

```
{
   "presets":["@babel/env"]
}
```

我们将安装一个精简版服务，以便我们可以在浏览器中测试我们的代码 -

```
npm install --save-dev lite-server
```

让我们添加 `babel` 命令来编译 `package.json` 中的代码 -

![通天命令](img/1a82d02d81436888590b3a9d9655b700.png)

我们还添加了调用 `lite-server` 的构建命令。

`Babel-polyfill` 与 `babel-core` 包一起安装。`babel-polyfill` 将在 `node_modules` 中可用，如下所示 -

![节点模块](img/4c245c52473f953525094b0616de761e.png)

我们将进一步致力于承诺并使用 `babel-polyfill` 。

### ES6 - 承诺

```
let timingpromise = new Promise((resolve, reject) => {
   setTimeout(function() {
      resolve("Promise is resolved!");
   }, 1000);
});

timingpromise.then((msg) => {
   console.log("%c"+msg, "font-size:25px;color:red;");
});
```

### 命令

```
npx babel promise.js --out-file promise_es5.js
```

### BabelJS-ES5

```
"use strict";

var timingpromise = new Promise(function (resolve, reject) {
   setTimeout(function () {
      resolve("Promise is resolved!");
   }, 1000);
});

timingpromise.then(function (msg) {
   console.log("%c"+msg, "font-size:25px;color:red;");
});
```

编译不需要改变任何东西。`Promise` 的代码已按原样转译。但是，即使我们已经将代码编译为 `es5`，不支持 `Promise` 的浏览器也会抛出错误。

为了解决这个问题，我们需要添加polyfill以及最终的`es5`编译代码。要在浏览器中运行代码，我们将从 `node_modules` 中获取 `babel-polyfill` 文件并将其添加到我们想要使用 `Promise` 的 `.html` 文件中，如下所示 -

### 索引.html

```
<html>
   <head>
   </head>
   <body>
      <h1>Babel Polyfill Testing</h1>
      <script type="text/javascript" src="node_modules/babel-polyfill/dist/polyfill.min.js"></script>
      <script type="text/javascript" src="promise_es5.js"></script>
   </body>
</html>
```

### 输出

![Babel Polyfill 测试](img/164eac911fdd29ac4c1dc5a5b82c1b4d.png)

在 `index.html` 文件中，我们使用了 `node_modules` 中的 `polyfill.min.js` 文件，然后是 `promise_es5.js` -

```
<script type="text/javascript" src="node_modules/babel-polyfill/dist/polyfill.min.js"></script>
<script type="text/javascript" src="promise_es5.js"></script>
```

**注意**- Polyfill 文件必须在主 javascript 调用之前开始使用。

## 字符串填充

字符串填充根据指定的长度从左侧添加另一个字符串。字符串填充的语法如下所示 -

### 句法

```
str.padStart(length, string);
str.padEnd(length, string);
```

### 例子

```
const str = 'abc';

console.log(str.padStart(8, '_'));
console.log(str.padEnd(8, '_'));
```

### 输出

```
_____abc
abc_____
```

### 巴别塔 - ES5

```
npx babel strpad.js --out-file strpad_es5.js
```

### 命令

```
'use strict';

var str = 'abc';

console.log(str.padStart(8, '_'));
console.log(str.padEnd(8, '_'));
```

`.js` 必须与 `babel-polyfill` 一起使用，如下所示 -

### 测试.html

```
<!DOCTYPE html>
<html>
   <head>
      <title>BabelJs Testing </title>
   </head>
   <body>
      <script src="node_modules/babel-polyfill/dist/polyfill.min.js" type="text/javascript"></script>
      <script type="text/javascript" src="strpad_es5.js"></script>
   </body>
</html>
```

![字符串填充输出](img/a3e20aa4c9e89ce7e2fd86d3c8ccea64.png)

## 映射、集合、WeakSet、WeakMap

本节我们将学习 `Map`、`Set`、`WeakSet`、`WeakMap`。

*   `Map` 是一个具有键/值对的对象。
*   `Set` 也是一个对象，但具有唯一的值。
*   `WeakMap` 和 `WeakSet` 也是具有键/值对的对象。

`Map`、`Set`、`WeakMap` 和 `WeakSet` 是 ES6 中添加的新功能。为了将其转译为在旧版浏览器中使用，我们需要使用 polyfill。我们将研究一个示例并使用 polyfill 来编译代码。

### 例子

```
let m = new Map(); //map example
m.set("0","A");
m.set("1","B");
console.log(m);

let set = new Set(); //set example
set.add('A');
set.add('B');
set.add('A');
set.add('B');
console.log(set);

let ws = new WeakSet(); //weakset example
let x = {};
let y = {};
ws.add(x);
console.log(ws.has(x));
console.log(ws.has(y));

let wm = new WeakMap(); //weakmap example
let a = {};
wm.set(a, "hello");
console.log(wm.get(a));
```

### 输出

```
Map(2) {"0" => "A", "1" => "B"}
Set(2) {"A", "B"}
true
false
hello
```

### 命令

```
npx babel set.js --out-file set_es5.js
```

### 巴别塔-ES5

```
"use strict";

var m = new Map(); //map example
m.set("0", "A");
m.set("1", "B");
console.log(m);

var set = new Set(); //set example
set.add('A');
set.add('B');
set.add('A');
set.add('B');
console.log(set);

var ws = new WeakSet(); //weakset example
var x = {};
var y = {};
ws.add(x);
console.log(ws.has(x));
console.log(ws.has(y));

var wm = new WeakMap(); //weakmap example
var a = {};
wm.set(a, "hello");
console.log(wm.get(a));
```

`.js` 必须与 `babel-polyfill` 一起使用，如下所示 -

### 测试.html

```
<!DOCTYPE html>
<html>
   <head>
      <title>BabelJs Testing</title>
   </head>
   <body>
      <script src="node_modules/babel-polyfill/dist/polyfill.min.js" type="text/javascript"></script>
      <script type="text/javascript" src="set_es5.js"></script>
   </body>
</html>
```

### 输出

![弱映射输出](img/4bf6f0f44d292fd91336471bf15aa408.png)

## 数组方法

数组可以使用许多属性和方法；例如，`Array.from`、`Array.includes` 等。

让我们考虑以下示例以更好地理解这一点。

### 例子

**数组方法.js**

```
var arrNum = [1, 2, 3];

console.log(arrNum.includes(2));
console.log(Array.from([3, 4, 5], x => x + x));
```

**输出**

```
true
[6, 8, 10]
```

### 命令

```
npx babel arraymethods.js --out-file arraymethods_es5.js
```

### Babel-es5

```
"use strict";

var arrNum = [1, 2, 3];

console.log(arrNum.includes(2));
console.log(Array.from([3, 4, 5], function (x) {
return x + x;
}));
```

数组上使用的方法按原样打印。为了让它们在旧版浏览器上工作，我们需要在开始处添加 polyfill 文件，如下所示 -

### 索引.html

```
<html>
   <head></head>
   <body>
      <h1>Babel Polyfill Testing</h1>
      <script type="text/javascript" src="node_modules/babel-polyfill/dist/polyfill.min.js"></script>
      <script type="text/javascript" src="arraymethods_es5.js"></script>
   </body>
</html>
```

### 输出

![J 数组方法](img/9941d5d68f194df5ed070885f5296a2c.png)