# ExpressJS - 脚手架

脚手架使我们能够轻松地创建`Web应用程序的骨架`。我们手动创建公共目录，添加中间件，创建单独的路由文件等。脚手架工具为我们设置所有这些东西，以便我们可以直接开始构建我们的应用程序。

## 使用 Yeoman

我们将使用的脚手架称为`Yeoman`。它是一个为`Node.js`构建的脚手架工具，但也有其他几个框架（如 Flask、rails、django 等）的生成器。

### 安装 Yeoman

要安装 `Yeoman`，请在终端中输入以下命令：

```
npm install -g yeoman
```

`Yeoman` 使用生成器构建应用程序。要查看`npm`上可与 `Yeoman` 一起使用的生成器，您可以单击此[链接](http://yeoman.io/generators/)。

### 安装 Express 生成器

在本教程中，我们将使用`'generator-Express-simple'`。要安装此生成器，请在终端中输入以下命令：

```
npm install -g generator-express-simple
```

### 使用生成器创建应用

要使用此生成器，请输入以下命令：

```
yo express-simple test-app
```

您将被问到一些简单的问题，例如您想在应用程序中使用哪些功能。选择以下答案，或者如果您已经了解这些技术，则可以选择您想要的技术。

```
express-simple comes with bootstrap and jquery
[?] Select the express version you want: 4.x
[?] Do you want an mvc express app: Yes
[?] Select the css preprocessor you would like to use: sass
[?] Select view engine you would like to use: jade
[?] Select the build tool you want to use for this project: gulp
[?] Select the build tool you want to use for this project: gulp
[?] Select the language you want to use for the build tool: javascript
   create public/sass/styles.scss
   create public/js/main.js
   create views/layout.jade
   create views/index.jade
   create views/404.jade
   create app.js
   create config.js
   create routes/index.js
   create package.json
   create bower.json
identical .bowerrc
identical .editorconfig
identical .gitignore
identical .jshintrc
   create gulpfile.js

I'm all done. Running bower install & npm install for you to install the
required dependencies. If this fails, try running the command yourself.
```

然后，它将为您创建一个新应用程序，安装所有依赖项，向您的应用程序添加几个页面（主页、404 未找到页面等），并为您提供一个可以使用的目录结构。

## 总结

这个生成器为我们创建了一个非常简单的结构。探索适用于 `Express` 的众多生成器，并选择一款最适合您的生成器。使用所有生成器的步骤都是相同的。您需要安装一个生成器，并使用 `Yeoman` 运行它；它会问您一些问题，然后根据您的答案为您的应用程序创建一个框架。