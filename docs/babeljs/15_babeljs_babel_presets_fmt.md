# BabelJS - Babel 预设

Babel 预设是 `babel-transpiler` 的配置详细信息，告诉它以指定的模式进行转译。以下是我们将在本章中讨论的一些最流行的预设：

*   `ES2015`
*   `环境`
*   `反应`

我们需要使用具有我们想要转换代码的环境的预设。例如，`es2015` 预设会将代码转换为 `es5`。预设值 `env` 也将转换为 `es5`。它还具有附加功能，即选项。如果您希望最新版本的浏览器支持该功能，则仅当这些浏览器不支持该功能时，`babel` 才会转换代码。使用预设 `React`，`Babel` 将在反应时转译代码。

要使用预设，我们需要在项目根文件夹中创建 `.babelrc` 文件。为了展示工作原理，我们将创建一个项目设置，如下所示。

## 命令

```
npm init
```

![工作预设](img/bc32e875f91d30c0417627352e8d650a.png)

我们必须按如下方式安装所需的 `babel` 预设以及 `babel cli`、`babel core` 等。

## 通天塔 6 包

```
npm install babel-cli babel-core babel-preset-es2015 --save-dev
```

## 巴别塔 7 包

```
npm install @babel/cli @babel/core @babel/preset-env --save-dev
```

**注意** - `babel-preset-es2015` 从 `babel 7` 开始已弃用。

## `es2015` 或 `@babel/env`

在项目的根目录中创建 `.babelrc` 文件 (`babel 6`)：

![Babelrc 环境](img/3555b396f50cb136b18017b50dbfd542.png)

在 `.babelrc` 中，预设是 `es2015`。这是向 `babel` 编译器表明我们希望将代码转换为 `es2015`。

对于 `babel 7`，我们需要使用预设如下：

```
{
   "presets":["@babel/env"]
}
```

这是安装后的 `package.json`：

![安装后打包Json](img/4f6b8aec2cc0faa12c2929859f687270.png)

由于我们已经在本地安装了 `babel`，因此我们在 `package.json` 的 `scripts` 部分添加了 `babel` 命令。

让我们用一个简单的例子来检查使用预设 `es2015` 的转译。

## 例子

**main.js**

```
let arrow = () => {
   return "this is es6 arrow function";
}
```

转换为 `es5` 如下所示。

## 命令

```
npx babel main.js --out-file main_es5.js
```

**main_es5.js**

```
"use strict";

var arrow = function arrow() {
   return "this is es6 arrow function";
};
```

# 环境

使用 `Env` 预设，您可以指定最终代码要转译到的环境。

我们将使用上面创建的相同项目设置，并将预设从 `es2015` 更改为 `env`，如下所示。

![更改预设 Es2015](img/e8c4e4d85c914ec8888be9c492af18e5.png)

此外，我们还需要安装 `babel-preset-env`。我们将执行下面给出的命令来安装它。

## 命令

```
npm install babel-preset-env --save-dev
```

我们将再次编译 `main.js` 并查看输出。

**main.js**

```
let arrow = () => {
   return "this is es6 arrow function";
}
```

## 命令

```
npx babel main.js --out-file main_env.js
```

**main_env.js**

```
"use strict";

var arrow = function arrow() {
   return "this is es6 arrow function";
};
```

我们看到转译后的代码是 `es5`。如果我们知道代码将要执行的环境，我们可以使用此预设来指定它。例如，如果我们将 `chrome` 和 `firefox` 的浏览器指定为最新版本，如下所示。

![浏览器](img/c070a5376486a0ef4d4f0d5052b92fe3.png)

## 命令

```
npx babel main.js --out-file main_env.js
```

**main_env.js**

```
"use strict";

let arrow = () => {
   return "this is es6 arrow function";
};
```

我们现在得到了箭头函数语法。它不会被转译为 `ES5` 语法。这是因为我们希望代码支持的环境已经支持箭头函数。

`Babel` 负责使用 `babel-preset-env` 根据环境编译代码。我们也可以基于 `nodejs` 环境进行定向编译，如下图。

![Nodejs环境](img/756288163e3e2adc48e218663e7f3d0d.png)

最终编译出来的代码如下图所示。

## 命令

```
npx babel main.js --out-file main_env.js
```

**main_env.js**

```
"use strict";

let arrow = () => {
   return "this is es6 arrow function";
};
```

`Babel` 根据当前版本的 `Node.js` 编译代码。

# 反应预设

当我们使用 `Reactjs` 时，我们可以使用 `react` 预设。我们将研究一个简单的示例，并使用反应预设来查看输出。

要使用预设，我们需要安装 `babel-preset-react` (`babel 6`)，如下所示：

```
npm install --save-dev babel-preset-react
```

对于 `babel 7`，如下：

```
npm install --save-dev @babel/preset-react
```

`babel6` 对 `.babelrc` 的更改如下：

![更改 Babelrc](img/f26dee0896c2f9e37f1d546c96e9c4e7.png)

对于通天塔 7

```
{
   "presets": ["@babel/preset-react"]
}
```

**main.js**

```
<h1>Hello, world!</h1>
```

## 命令

```
npx babel main.js --out-file main_env.js
```

**main_env.js**

```
React.createElement(
   "h1",
   null,
   "Hello, world!"
);
```

`main.js` 中的代码通过预设：`react` 转换为 `reactjs` 语法。