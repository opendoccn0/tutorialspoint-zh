# BabelJS-CLI

Babel 带有内置的命令行界面，可用于编译代码。

创建一个您将在其中工作的目录。在这里，我们创建了名为`babelproject`的目录。让我们使用`nodejs`来创建项目详细信息。

我们使用`npm init`创建项目，如下所示 -

![Npm 初始化](img/0dea7e756849c34592df69cd40be5961.png)

这是我们创建的项目结构。

![项目结构](img/b6e75fa4620b1b6fc641704842e890d9.png)

现在要使用 Babel，我们需要安装 Babel cli、Babel 预设、Babel 核心，如下所示 -

### babel-cli

执行以下命令安装 `babel-cli` -

```
npm install --save-dev babel-cli
```

![巴别尔Cli](img/b4b8ba57b1176f5b5f757c6173d07bfa.png)

### babel 预设

执行以下命令安装 `babel-preset` -

```
npm install --save-dev babel-preset-env
```

![通天塔预设](img/51b2d3cbe1e1dd28c7c7d96c237c309e.png)

### babel 核心

执行以下命令来安装 `babel-core` -

```
npm install --save-dev babel-core
```

![巴别塔核心](img/e005d37fee04caa7a54849e429a7b937.png)

安装后，以下是 `package.json` 中提供的详细信息 -

我们已经在项目本地安装了 babel 插件。这样做是为了我们可以根据项目需求以及不同版本的 `babeljs` 在我们的项目中以不同的方式使用 babel。`Package.json` 给出了所使用的 `babeljs` 的版本详细信息。

为了在我们的项目中使用 babel，我们需要在 `package.json` 中指定相同的内容，如下所示 -

![封装Json](img/8c1dd55a4c9dd63cd1c10a4484d35390.png)

Babel主要用于编译`JavaScript`代码，它将具有向后兼容性。现在，我们将在 `ES6 -> ES5` 或 `ES7 -> ES5` 以及 `ES7->ES6` 等中编写代码。

为了在执行时向 Babel 提供相同的指令，我们需要在根文件夹中创建一个名为 `.babelrc` 的文件。它包含一个 `json` 对象，其中包含预设的详细信息，如下所示 -

![Json对象](img/dc644ea6056ca181e09fe6e62692b1c3.png)

我们将创建 `JavaScript` 文件 `index.js` 并使用 Babel 将其编译为 `es2015`。在此之前，我们需要安装 `es2015` 预设，如下所示 -

![安装es2015](img/f614f9001371a0e96aaba887648cd3e1.png)

在`index.js`中，我们使用箭头函数创建了一个函数，这是`es6`中添加的新功能。使用 Babel，我们将代码编译为 `es5`。

![Js_索引](img/11a409cbf283aa61b38f9f5023ddad90.png)

要执行到 `es2015`，使用以下命令 -

```
npx babel index.js
```

### 输出

![es2015输出](img/ab15bb955d5bc1ae045f6fb07684e0bf.png)

它显示了 `es5` 中的 `index.js` 代码，如上所示。

我们可以通过执行命令将输出存储在文件中，如下所示 -

```
npx babel index.js --out-file index_es5.js
```

### 输出

![执行](img/a0826e7d18e04752808773734d5a4d99.png)

这是我们创建的文件，`index_es5.js` -

![创建索引](img/462da679ebaea96e0f05023662e1f112.png)