# VueJS - 环境设置

* * *

安装 VueJS 有多种方法。前面讨论了如何进行安装的一些方法。

## 直接在 HTML 文件中使用 <script> 标签

```
<html>
   <head>
      <script type = "text/javascript" src = "vue.min.js"></script>
   </head>
   <body></body>
</html>

```

访问 VueJS 的主页**https://vuejs.org/v2/guide/installation.html**并根据需要下载 vue.js。有两个版本可供使用——生产版本和开发版本。开发版本未最小化，而生产版本已最小化，如以下屏幕截图所示。开发版本将有助于项目开发过程中的警告和调试模式。

![安装](img/c640e564dc294cc8244056d2de4b203a.png)

## 使用CDN

我们还可以开始使用 CDN 库中的 VueJS 文件。链接[https://unpkg.com/vue](https://unpkg.com/vue)将提供最新版本的 VueJS。VueJS 还可以在 jsDelivr ( [https://cdn.jsdelivr.net/npm/vue/dist/vue.js](https://cdn.jsdelivr.net/npm/vue/dist/vue.js) ) 和 cdnjs ( [https://cdnjs.cloudflare.com/ajax/libs/vue/2.4.0/ ) 上使用vue.js](https://cdnjs.cloudflare.com/ajax/libs/vue/2.4.0/vue.js)）。

如果需要的话，我们可以在我们这边托管这些文件并开始 VueJS 开发。

## 使用 NPM

对于使用 VueJS 的大型应用程序，建议使用 npm 包安装。它配备了 Browserify 和 Webpack 以及其他必要的工具，有助于开发。以下是使用 npm 安装的命令。

```
npm  install vue

```

## 使用 CLI 命令行

VueJS 还提供 CLI 来安装 vue 并开始服务器激活。要使用 CLI 进行安装，我们需要安装 CLI，这是使用以下命令完成的。

```
npm install --global vue-cli

```

![CLI 命令行](img/8a2571e826e051ddf2ca6754b664d27d.png)

完成后，它会显示 VueJS 的 CLI 版本。安装需要几分钟时间。

```
+ vue-cli@2.8.2
added 965 packages in 355.414s

```

以下是使用 Webpack 创建项目的命令。

```
vue init webpack myproject

```

![选择命令提示符](img/d5b71dd6f44d2912cc99c5175ed2c0c0.png)

首先，请使用以下命令。

```
cd myproject
npm install
npm run dev

```

![命令提示符](img/4e91c7e35ea0135d765bead514a92696.png)

![国家公共管理](img/3696b3e776889d809445c3286a3e3d08.png)

一旦我们执行 npm run dev，它就会启动服务器并提供在浏览器中显示的 url，如下图所示。

![欢迎来到 VueJS](img/5cfaf02a77304971361baadc6607ec6f.png)

使用 CLI 的项目结构如下所示。

![命令行界面](img/6b5185f04cace2347f0d1c91d7151104.png)