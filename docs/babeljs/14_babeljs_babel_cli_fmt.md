# BabelJS - Babel CLI

BabelJS 带有一个内置的命令行界面，其中 JavaScript 代码可以使用易于使用的命令轻松编译为相应的 ECMA 脚本。我们将在本章中讨论这些命令的使用。

首先，我们将为我们的项目安装 `babel-cli`。我们将使用 `babeljs` 来编译代码。

为您的项目创建一个文件夹以使用 `babel-cli`。

## 命令

```bash
npm init
```

## 展示

![展示](img/c52bc586343e5db34646acfd276db053.png)

为上述项目创建的 `Package.json` -

![显示Json](img/254642f097e156eaec1421415c1e878a.png)

让我们运行命令来安装 `babel-cli`。

### babel 6 包

```bash
npm install --save-dev babel-cli
```

### babel 7 包

```bash
npm install --save-dev @babel/cli
```

## 展示

![安装包](img/09e7ae6766dfa8bc439c5f87afd58768.png)

我们已经安装了 `babel-cli`，这里是更新后的 `package.json` -

![更新包](img/80983bdd891b60802c004f47ed726340.png)

除此之外，我们还需要安装 `babel-preset` 和 `babel-core`。现在让我们看看安装命令。

### babel 6 的软件包

```bash
npm install --save-dev babel-preset-env
npm install --save-dev babel-core
```

### babel 7 的软件包

```bash
npm install --save-dev @babel/core
npm install --save-dev @babel/preset-env
```

这是上述命令的更新后的 `package.json` -

![更新包 Json](img/e6b191d88e2872a2ce73b4aee8969888.png)

由于我们需要编译为我们要编写的 JavaScript 代码以具有向后兼容性，因此我们将其编译为 ECMA Script 5。为此，我们需要指示 `babel` 查找预设，即编译将在其中的 `es` 版本完毕。我们需要在创建的项目的根文件夹中创建一个 `.babelrc` 文件，如下所示。

它包含一个 `json` 对象，其中包含以下预设详细信息 -

```json
{ "presets": ["env"] }
```

对于 `babel 7`，`.babelrc` 如下 -

```json
{
   "presets":["@babel/env"]
}
```

我们已经在项目本地安装了 `babel`。为了在我们的项目中使用 `babel`，我们需要在 `package.json` 中指定相同的内容，如下所示 -

![安装 Babel 本地](img/5f6f54947ff3f86c1f6fa31a44ac9035.png)

## 编译JS文件

现在我们准备编译 JavaScript 文件了。在你的项目中创建一个文件夹 `src`；在此文件夹中，创建一个名为 `main.js` 的文件并编写 `es6` javascript 代码，如下所示 -

### 命令

```bash
npx babel src/main.js
```

### 输出

![编译JS](img/6cf8e4951962d84d51d9e3513bb3d2fe.png)

在上面的例子中，`main.js` 中的代码在 `es5` 版本中显示在终端中。`es6` 中的箭头函数转换为 `es5`，如上所示。我们不会将编译后的代码存储在终端中，而是将其存储在不同的文件中，如下所示。

我们在项目中创建了一个文件夹，我们希望在其中存储编译后的文件。以下是编译输出并将其存储在我们想要的位置的命令。

### 命令

```bash
npx babel src/main.js --out-file out/main_out.js
```

### 输出

![编译 JS 输出](img/56a3476258299076f1ae30a47a1329ad.png)

命令中的选项 `--out-file` 帮助我们将输出存储在我们选择的文件位置。

如果我们希望每次更改主文件时都更新文件，请在命令中添加 `--watch` 或 `-w` 选项，如下所示。

### 命令

```bash
npx babel src/main.js --watch --out-file out/main_out.js
```

### 输出

![更新的文件输出](img/ffb35955d9286f5c86b8645133006bba.png)

您可以对主文件进行更改；此更改将反映在编译的文件中。

在上面的情况下，我们更改了日志消息，并且 `--watch` 选项不断检查是否有任何更改，并且相同的更改会添加到编译的文件中。

![更改主文件](img/4154ee046b3dcf833d7f9de0d72d64b1.png)

### 编译文件

![编译文件](img/e577530cbc88a1ee3d356f77ecd49152.png)

在前面的部分中，我们学习了如何编译单个文件。现在，我们将编译一个目录并将编译后的文件存储在另一个目录中。

在 `src` 文件夹中，我们将再创建一个名为 `main1.js` 的 `js` 文件。目前 `src` 文件夹中有 2 个 javascript 文件 `main.js` 和 `main1.js`。

以下是文件中的代码 -

**main.js**

```javascript
var arrowfunction = () => {
   console.log("Added changes to the log message");
}
```

**main1.js**

```javascript
var handler = () => {
   console.log("Added one more file");
}
```

以下命令将从 `src` 文件夹编译代码并将其存储在 `out/` 文件夹中。我们已删除 `out/` 文件夹中的所有文件并将其保留为空。我们将运行该命令并检查 `out/` 文件夹中的输出。

### 命令

```bash
npx babel src --out-dir out
```

我们在 `out` 文件夹中有 2 个文件 - `main.js` 和 `main1.js`

**main.js**

```javascript
"use strict";

var arrowfunction = function arrowfunction() {
   console.log("Added changes to the log message");
};
```

**main1.js**

```javascript
"use strict";

var handler = function handler() {
   console.log("Added one more file");
};
```

接下来，我们将执行下面给出的命令，使用 `babeljs` 将两个文件编译成一个文件。

### 命令

```bash
npx babel src --out-file out/all.js
```

### 输出

```javascript
"use strict";

var arrowfunction = function arrowfunction() {
   console.log("Added changes to the log message");
};
"use strict";

var handler = function handler() {
console.log("Added one more file");
};
```

如果我们想忽略某些文件的编译，我们可以使用选项 `--ignore` ，如下所示。

### 命令

```bash
npx babel src --out-file out/all.js --ignore src/main1.js
```

### 输出

**全部.js**

```javascript
"use strict";

var arrowfunction = function arrowfunction() {
   console.log("Added changes to the log message");
};
```

我们可以利用文件编译期间使用的插件选项。要使用插件，我们需要安装它，如下所示。

### 命令

```bash
npm install --save-dev babel-plugin-transform-exponentiation-operator
```

**世博.js**

```javascript
let sqr = 9 ** 2;
console.log(sqr);
```

### 命令

```bash
npx babel expo.js --out-file expo_compiled.js --plugins=babel-plugin-transform-exponentiation-operator
```

### 输出

```javascript
"use strict";

var sqr = Math.pow(9, 2);
console.log(sqr);
```

我们还可以在命令中使用预设，如下所示。

### 命令

```bash
npx babel src/main.js --out-file main_es5.js --presets=es2015
```

为了测试上述情况，我们从 `.babelrc` 中删除了预设选项。

**main.js**

```javascript
var arrowfunction = () => {
   console.log("Added changes to the log message");
}
```

**main_es5.js**

```javascript
"use strict";

var arrowfunction = function arrowfunction() {
   console.log("Added changes to the log message");
};
```

我们还可以从命令行忽略 `.babelrc`，如下所示 -

```bash
npx babel --no-babelrc src/main.js --out-file main_es5.js --presets=es2015
```

为了测试上述情况，我们已将预设添加回 `.babelrc` ，并且由于我们在命令中添加了 `--no-babelrc` ，因此相同的预设将被忽略。`main_es5.js` 文件详细信息如下 -

**main_es5.js**

```javascript
"use strict";

var arrowfunction = function arrowfunction() {
   console.log("Added changes to the log message");
};
```