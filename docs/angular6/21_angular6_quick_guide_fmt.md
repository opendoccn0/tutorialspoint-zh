# Angular 6 - 快速指南

# Angular 6 - 概述

Angular 有五个主要版本。发布的第一个版本是 Angular 1，也称为 AngularJS。Angular 1 之后是 Angular 2，与 Angular 1 相比，它有很多变化。

Angular 的结构基于组件/服务架构。AngularJS 基于模型视图控制器。2018 年 5 月发布的 Angular 6 被证明是一个重大突破，是 Angular 团队继 Angular 5 之后的最新版本。

Angular 6 与 Angular 5 几乎相同。它与 Angular 5 具有向后兼容性。在 Angular 5 中开发的项目可以在 Angular 5 中正常运行。

现在让我们看看 Angular 5 中的新功能和所做的更改。

## Angular 5 及其特性

Angular 5 于 2017 年 11 月发布。根据其速度和尺寸目标，它比 Angular 4 速度更快、尺寸更小。以下是 Angular 5 中引入的功能。

*   **HTTPClient API** - 引入 HTTPClient API 是为了弃用 HTTP 库。HTTPClient API 比 HTTP 库更快、更安全、更高效。
*   **多个导出别名** - 可以使用多个别名导出组件以简化迁移过程。
*   **国际化数字、日期和货币管道** - 引入新管道以实现更好的标准化。
*   **Lambda 支持** - 可以使用具有适当名称的 lambda 表达式来代替函数。
*   **构建优化器** - 引入了构建优化器。它优化了构建大小并提高了应用程序速度。Angular CLI 自动使用构建优化器。
*   **改进的编译器** - 从 Angular 5 开始的编译器支持增量编译，从而加快编译速度。编译器使用 TypeScript 转换，这是 TypeScript 2.3 及以后版本的一项新功能。

现在让我们看看 Angular 6 添加的新功能 -

*   **更新了 Angular CLI，命令行界面** - 添加了新命令，例如 `ng-update` 从以前的版本迁移到当前版本。`ng-add` 快速添加应用程序功能，使应用程序成为渐进式 Web 应用程序。
*   **更新的 CDK，组件开发套件** - 支持创建自定义 UI 元素，无需角度材料库。支持响应式网页设计布局。支持覆盖包来创建弹出窗口。
*   **更新了 Angular Material** - 添加了新的树组件，`mat-tree`，一个样式版本和 `cdk-tree`，一个无样式版本，以表示像树这样的层次结构。
*   **RxJS（反应式 JS 库）的使用**
*   **Angular Element** - 允许 Angular 组件作为 Web 组件发布，然后可以在任何 HTML 页面中使用。使用 Angular Element 包，可以轻松创建原生自定义元素。
*   多个验证器 - 允许多个验证器适用于表单生成器。
*   服务上的树摇动 - 现在树摇动也可以应用于服务以删除死代码。

# Angular 6 - 环境设置

在本章中，我们将讨论 Angular 6 所需的环境设置。要安装 Angular 6，我们需要以下内容 -

*   Nodejs
*   尼普
*   角度 CLI
*   用于编写代码的 IDE

Nodejs 必须大于 8.11，npm 必须大于 5.6。

## Nodejs

要检查您的系统上是否安装了 nodejs，请在终端中输入 `node -v`。这将帮助您查看系统上当前安装的 Nodejs 版本。

```
C:\>node -v
v8.11.3
```

如果它没有打印任何内容，请在您的系统上安装 nodejs。要安装 nodejs，请进入 nodejs 主页 [https://nodejs.org/en/download/](https://nodejs.org/en/download/) 并根据您的操作系统安装软件包。

Nodejs 的主页如下所示 -

![NodeJS 主页](img/174f505a6f9790548de8a55a8ff18537.png)

根据您的操作系统，安装所需的软件包。一旦安装了 nodejs，npm 也会随之安装。要检查 npm 是否已安装，请在终端中输入 `npm -v`。它应该显示 npm 的版本。

```
C:\>npm -v
5.6.0
```

在 Angular CLI 的帮助下，Angular 4 安装非常简单。访问 Angular 主页 [https://cli.angular.io/](https://cli.angular.io/) 获取命令参考。

![角度 CLI](img/6742e2dfddaf3a39684aeef0406d5007.png)

输入 `npm install -g @angular/cli`，在您的系统上安装 Angular cli。

![安装 Angular CLI](img/d192a3c166c500918055cf2f64c914d4.png)

安装 Angular CLI 后，您将在终端中获得上述安装。您可以使用您选择的任何 IDE，即 WebStorm、Atom、Visual Studio Code 等。

项目设置的详细信息将在下一章中解释。

# Angular 6 - 项目设置

AngularJS 基于模型视图控制器，而 Angular 4 基于组件结构。Angular 6 的工作结构与 Angular4 相同，但速度比 Angular4 更快。

Angular6 使用 TypeScript 2.9 版本，而 Angular 4 使用 TypeScript 2.2 版本。这带来了性能上的很大差异。

为了安装 Angular 6，Angular 团队提出了 Angular CLI，它简化了安装过程。您需要运行一些命令来安装 Angular 6。

转至此站点 [https://cli.angular.io](https://cli.angular.io) 安装 Angular CLI。

![角度 CLI](img/7c0bdc76ae89585faf6016ff00d08418.png)

要开始安装，我们首先需要确保安装了最新版本的 Nodejs 和 npm。npm 包与 nodejs 一起安装。

访问 Nodejs 站点 [https://nodejs.org/en/](https://nodejs.org/en/)。

![下载 NodeJs](img/174f505a6f9790548de8a55a8ff18537.png)

推荐用户使用最新版本的 Nodejs v8.11.3。已经拥有大于 8.11 的 nodejs 的用户可以跳过上述过程。安装 nodejs 后，您可以使用命令 `node -v` 在命令行中检查 node 的版本，如下所示 -

```
node -v
v8.11.3
```

命令提示符显示 v8.11.3。一旦安装了 nodejs，npm 也会随之安装。

要检查 npm 的版本，请在终端中键入命令 `npm -v`。它将显示 npm 的版本，如下所示。

```
npm -v
v5.6.0
```

npm 的版本是 5.6.0。现在我们已经安装了 Nodejs 和 npm，让我们运行 Angular cli 命令来安装 Angular 6。您将在网页上看到以下命令 -

```
npm install -g @angular/cli //command to install angular 6
ng new Angular 6-app // name of the project
cd my-dream-app
ng serve
```

让我们从命令行中的第一个命令开始，看看它是如何工作的。

首先，我们将创建一个空目录，在其中运行 Angular CLI 命令。

```
npm install -g @angular/cli //command to install angular 6
```

我们创建了一个空文件夹 `ProjectA4` 并安装了 Angular CLI 命令。我们还使用 `-g` 全局安装 Angular CLI。现在，您可以在任何目录或文件夹中创建 Angular 4 项目，并且不必明智地安装 Angular CLI 项目，因为它全局安装在您的系统上，您可以从任何目录使用它。

现在让我们检查 Angular CLI 是否已安装。要检查安装情况，请在终端中运行以下命令 -

```
ng -v
     _                      _                 ____ _     ___
    / \   _ __   __ _ _   _| | __ _ _ __     / ___| |   |_ _|
   / ? \ | '_ \ / _` | | | | |/ _` | '__|   | |   | |    | |
  / ___ \| | | | (_| | |_| | | (_| | |      | |___| |___ | |
 /_/   \_\_| |_|\__, |\__,_|_|\__,_|_|       \____|_____|___|
                |___/

Angular CLI: 6.1.3
Node: 8.11.3
OS: win32 x64
Angular:
...

Package                      Version

@angular-devkit/architect    0.7.3
@angular-devkit/core         0.7.3
@angular-devkit/schematics   0.7.3
@schematics/angular          0.7.3
@schematics/update           0.7.3
rxjs                         6.2.2
typescript                   2.9.2
```

我们得到了 `@angular/cli` 版本，目前是 6.1.3。运行的节点版本是 8.11.3，还有操作系统详细信息。上面的详细信息告诉我们，我们已经成功安装了 Angular cli，现在我们准备开始我们的项目了。

我们现在已经安装了 Angular 6。现在让我们在 Angular 6 中创建第一个项目。要在 Angular 6 中创建项目，我们将使用以下命令 -

```
ng new projectname
```

我们将项目命名为 `ng new Angular6App`。

现在让我们在命令行中运行上述命令。

```
ng new Angular6App
CREATE Angular6App/angular.json (3593 bytes)
CREATE Angular6App/package.json (1317 bytes)
CREATE Angular6App/README.md (1028 bytes)
CREATE Angular6App/tsconfig.json (408 bytes)
CREATE Angular6App/tslint.json (2805 bytes)
CREATE Angular6App/.editorconfig (245 bytes)
CREATE Angular6App/.gitignore (503 bytes)
CREATE Angular6App/src/favicon.ico (5430 bytes)
CREATE Angular6App/src/index.html (298 bytes)
CREATE Angular6App/src/main.ts (370 bytes)
CREATE Angular6App/src/polyfills.ts (3194 bytes)
CREATE Angular6App/src/test.ts (642 bytes)
CREATE Angular6App/src/styles.css (80 bytes)
CREATE Angular6App/src/browserslist (375 bytes)
CREATE Angular6App/src/karma.conf.js (964 bytes)
CREATE Angular6App/src/tsconfig.app.json (170 bytes)
CREATE Angular6App/src/tsconfig.spec.json (256 bytes)
CREATE Angular6App/src/tslint.json (314 bytes)
CREATE Angular6App/src/assets/.gitkeep (0 bytes)
CREATE Angular6App/src/environments/environment.prod.ts (51 bytes)
CREATE Angular6App/src/environments/environment.ts (642 bytes)
CREATE Angular6App/src/app/app.module.ts (314 bytes)
CREATE Angular6App/src/app/app.component.html (1141 bytes)
CREATE Angular6App/src/app/app.component.spec.ts (1010 bytes)
CREATE Angular6App/src/app/app.component.ts (215 bytes)
CREATE Angular6App/src/app/app.component.css (0 bytes)
CREATE Angular6App/e2e/protractor.conf.js (752 bytes)
CREATE Angular6App/e2e/tsconfig.e2e.json (213 bytes)
CREATE Angular6App/e2e/src/app.e2e-spec.ts (307 bytes)
CREATE Angular6App/e2e/src/app.po.ts (208 bytes)
```

项目 `Angular6App` 已成功创建。它会安装我们的项目在 Angular 6 中运行所需的所有必需包。现在让我们切换到创建的项目，该项目位于 `Angular6App` 目录中。在命令行中更改目录 - `cd Angular 6-app`。

我们将使用 Visual Studio Code IDE 来处理 Angular 6；您可以使用任何 IDE，即 Atom、WebStorm 等。

# Visual Studio Code 下载与安装

要下载 Visual Studio Code，请访问[https://code.visualstudio.com/](https://code.visualstudio.com/)并单击`“下载 Windows 版”`。

![视觉工作室代码](img/92145b3272b30808d5f73edbf7a178fd.png)

单击`“下载 Windows 版”`以安装 IDE 并运行安装程序以开始使用 IDE。

编辑器如下所示 -

![Angular CLI 编辑器](img/4f396516187a98e1acfcdc5bf9a7dc18.png)

# Angular 6 项目创建与设置

我们还没有启动任何项目。现在让我们看看使用 angular-cli 创建的项目。

![Angular6App 项目](img/db917d46df408723b6ffa212784f5d1a.png)

现在我们已经有了项目的文件结构，让我们使用以下命令编译我们的项目 -

```
ng serve
```

`ng serve`命令构建应用程序并启动 Web 服务器。

```
** Angular Live Development Server is listening on localhost:4200, open your browser on http://localhost:4200/ **
...
Date: 2018-08-18T11:17:54.745Z
Hash: 0ace6c8a055c58d1734c
Time: 20490ms
chunk {main} main.js, main.js.map (main) 10.7 kB [initial] [rendered]
chunk {polyfills} polyfills.js, polyfills.js.map (polyfills) 227 kB [initial] [rendered]
chunk {runtime} runtime.js, runtime.js.map (runtime) 5.22 kB [entry] [rendered]
chunk {styles} styles.js, styles.js.map (styles) 15.6 kB [initial] [rendered]
chunk {vendor} vendor.js, vendor.js.map (vendor) 3.27 MB [initial] [rendered]
i ?wdm?: Compiled successfully.
```

Web 服务器在端口 4200 上启动。在浏览器中键入 url `http://localhost:4200/`并查看输出。您将被引导至以下屏幕 -

![角度应用程序](img/356e754739adb4fbc00b234b621b2aa3.png)

现在让我们进行一些更改以显示以下内容 -

`“欢迎来到 Angular 6 项目”`

![Angular 6 项目](img/ac9724bdf590ca9d118014092c8c3578.png)

我们对文件`app.component.html`和`app.component.ts`进行了更改。我们将在后续章节中对此进行更多讨论。

让我们完成项目设置。如果您看到我们使用了端口 4200，这是 Angular-cli 在编译时使用的默认端口。如果您愿意，可以使用以下命令更改端口 -

```
ng serve --host 0.0.0.0 -port 4205
```

## 应用程序文件夹结构

Angular 6 应用程序文件夹具有以下文件夹结构-

*   `e2e` - 端到端测试文件夹。e2e 主要用于集成测试，有助于确保应用程序正常运行。
*   `node_modules` - 安装的npm包是node_modules。您可以打开该文件夹并查看可用的包。
*   `src` - 该文件夹是我们使用 Angular 4 处理项目的位置。

Angular 6 应用程序文件夹具有以下文件结构-

*   `.angular-cli.json` - 它基本上包含项目名称、cli 版本等。
*   `.editorconfig` - 这是编辑器的配置文件。
*   `.gitignore` - 应将 .gitignore 文件提交到存储库中，以便与克隆存储库的任何其他用户共享忽略规则。
*   `karma.conf.js` - 用于通过Protractor进行单元测试。karma.conf.js 文件中提供了该项目所需的所有信息。
*   `package.json` - package.json 文件告诉您运行 npm install 时哪些库将安装到 node_modules 中。

目前，如果您在编辑器中打开该文件，您将看到其中添加了以下模块。

```
"@angular/animations": "^6.1.0",
"@angular/common": "^6.1.0",
"@angular/compiler": "^6.1.0",
"@angular/core": "^6.1.0",
"@angular/forms": "^6.1.0",
"@angular/http": "^6.1.0",
"@angular/platform-browser": "^6.1.0",
"@angular/platform-browser-dynamic": "^6.1.0",
"@angular/router": "^6.1.0",
"core-js": "^2.5.4",
"rxjs": "^6.0.0",
"zone.js": "~0.8.26"
```

如果您需要添加更多库，可以在此处添加这些库并运行 npm install 命令。

*   `protractor.conf.js` - 这是应用程序所需的测试配置。
*   `tsconfig.json` - 这基本上包含编译期间所需的编译器选项。
*   `tslint.json` - 这是配置文件，其中包含编译时要考虑的规则。

src文件夹是主文件夹，其内部具有不同的文件结构。

### 应用程序

它包含下述文件。这些文件默认由 angular-cli 安装。

*   `app.module.ts` - 如果打开该文件，您将看到代码引用了导入的不同库。Angular-cli 使用这些默认库进行导入 - Angular/core、平台浏览器。名称本身就解释了库的用法。

它们被导入并保存到声明、导入、提供者和引导等变量中。

```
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

**声明** - 在声明中，存储对组件的引用。App组件是每当启动新项目时创建的默认组件。我们将在不同的部分学习如何创建新组件。

**导入** - 这将导入如上所示的模块。目前，BrowserModule 是从 @angular/platform-b​​rowser 导入的导入的一部分。

**提供者** - 这将引用创建的服务。该服务将在后续章节中讨论。

**bootstrap** - 这引用了创建的默认组件，即 AppComponent。

*   `app.component.css` - 您可以在这里编写您的 css 结构。现在，我们已经向 div 添加了背景颜色，如下所示。

```
.divdetails{
   background-color: #ccc;
}
```

*   `app.component.html` - html 代码将在此文件中可用。

```
<!--The content below is only a placeholder and can be replaced.-->
<div class = "divdetails">
   <div style = "text-align:center">
      <h1>
         Welcome to {{title}}!
      </h1>
      <img width = "300" src =    "data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNv
         ZGluZz0idXRmLTgiPz4NCjwhLS0gR2VuZXJhdG9yOiBBZG9iZSBJbGx1c3Ry
         YXRvciAxOS4xLjAsIFNWRyBFeHBvcnQgUGx1Zy1JbiAuIFNWRyBWZXJzaW9
         uOiA2LjAwIEJ1aWxkIDApICAtLT4NCjxzdmcgdmVyc2lvbj0iMS4xIiBpZD0i
         TGF5ZXJfMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4b
         Wxuczp4bGluaz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94bGluayIgeD0iMHB
         4IiB5PSIwcHgiDQoJIHZpZXdCb3g9IjAgMCAyNTAgMjUwIiBzdHlsZT0iZW5hY
         mxlLWJhY2tncm91bmQ6bmV3IDAgMCAyNTAgMjUwOyIgeG1sOnNwYWNlPSJwcmV
         zZXJ2ZSI+DQo8c3R5bGUgdHlwZT0idGV4dC9jc3MiPg0KCS5zdDB7ZmlsbDojR
         EQwMDMxO30NCgkuc3Qxe2ZpbGw6I0MzMDAyRjt9DQoJLnN0MntmaWxsOiNGRkZ
         GRkY7fQ0KPC9zdHlsZT4NCjxnPg0KCTxwb2x5Z29uIGNsYXNzPSJzdDAiIHBva
         W50cz0iMTI1LDMwIDEyNSwzMCAxMjUsMzAgMzEuOSw2My4yIDQ2LjEsMTg2LjM
         gMTI1LDIzMCAxMjUsMjMwIDEyNSwyMzAgMjAzLjksMTg2LjMgMjE4LjEsNjMuMi
         AJIi8+DQoJPHBvbHlnb24gY2xhc3M9InN0MSIgcG9pbnRzPSIxMjUsMzAgMTI1L
         DUyLjIgMTI1LDUyLjEgMTI1LDE1My40IDEyNSwxNTMuNCAxMjUsMjMwIDEyNSwy
         MzAgMjAzLjksMTg2LjMgMjE4LjEsNjMuMiAxMjUsMzAgCSIvPg0KCTxwYXRoIGN
         sYXNzPSJzdDIiIGQ9Ik0xMjUsNTIuMUw2Ni44LDE4Mi42aDBoMjEuN2gwbDExLj
         ctMjkuMmg0OS40bDExLjcsMjkuMmgwaDIxLjdoMEwxMjUsNTIuMUwxMjUsNTIuM
         UwxMjUsNTIuMUwxMjUsNTIuMQ0KCQlMMTI1LDUyLjF6IE0xNDIsMTM1LjRIMTA4b
         DE3LTQwLjlMMTQyLDEzNS40eiIvPg0KPC9nPg0KPC9zdmc+DQo=">
   </div>
   <h2>Here are some links to help you start: </h2>
   <ul>
      <li>
         <h2>
            <a target = "_blank" href="https://angular.io/tutorial">Tour of Heroes</a>
         </h2>
      </li>
      <li>
         <h2>
            <a target = "_blank" href = "https://github.com/angular/angular-cli/wiki">
               CLI Documentation
            </a>
         </h2>
      </li>
      <li>
         <h2>
            <a target = "_blank" href="http://angularjs.blogspot.ca/">Angular blog</a>
         </h2>
      </li>
   </ul>
</div>
```

这是当前项目创建时可用的默认 html 代码。

*   `app.component.spec.ts` - 这些是自动生成的文件，其中包含源组件的单元测试。
*   `app.component.ts` - 组件的类在此处定义。您可以在.ts文件中对html结构进行处理。处理将包括连接数据库、与其他组件交互、路由、服务等活动。

文件的结构如下 -

```
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'app';
}
```

### 资产

您可以在此文件夹中保存您的图像、js 文件。

### 环境

此文件夹包含生产或开发环境的详细信息。该文件夹包含两个文件。

*   `environment.prod.ts`
*   `environment.ts`

这两个文件都详细说明了最终文件是否应在生产环境或开发环境中编译。

Angular 4 应用程序文件夹的附加文件结构包括以下内容 -

### 图标.ico

该文件通常位于网站的根目录中。

### 索引.html

这是浏览器中显示的文件。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>HTTP Search Param</title>
      <base href = "/">
      <link href = "https://fonts.googleapis.com/icon?family=Material+Icons" rel = "stylesheet">
      <link href = "https://fonts.googleapis.com/css?family=Roboto|Roboto+Mono" rel = "stylesheet">
      <link href = "styles.c7c7b8bf22964ff954d3.bundle.css" rel = "stylesheet">
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel = "icon" type = "image/x-icon" href = "favicon.ico">
   </head>
   <body>
      <app-root></app-root>
   </body>
</html>
```

主体有`<app-root></app-root>`。这是在`app.component.ts`文件中使用的选择器，并将显示 app.component.html 文件中的详细信息。

# Angular 6 - 组件

## 主要.ts

`main.ts` 是我们开始项目开发的文件。首先导入我们需要的基本模块。现在，如果您看到 `Angular/Core`、`Angular/platform-browser-dynamic`、`app.module` 和 `environment` 是在 Angular-CLI 安装和项目设置过程中默认导入的。

```
import { enableProdMode } from '@angular/core';
import { platformBrowserDynamic } from '@angular/platform-browser-dynamic';
import { AppModule } from './app/app.module';
import { environment } from './environments/environment';
if (environment.production) {
   enableProdMode();
}
platformBrowserDynamic().bootstrapModule(AppModule);
```

`platformBrowserDynamic().bootstrapModule(AppModule)` 具有父模块引用 `AppModule`。因此，当它在浏览器中执行时，调用的文件是 `index.html`。`Index.html` 内部引用 `main.ts`，当以下代码执行时，它调用父模块，即 `AppModule` -

```
platformBrowserDynamic().bootstrapModule(AppModule);
```

当 `AppModule` 被调用时，它会调用 `app.module.ts`，后者根据 `boostrap` 进一步调用 `AppComponent`，如下所示 -

```
bootstrap: [AppComponent]
```

在 `app.component.ts` 中，有一个 `selector: app-root`，它在 `index.html` 文件中使用。这将显示 `app.component.html` 中存在的内容。

以下内容将显示在浏览器中 -

![应用模块](img/cf3f5b4e66eac244895a91835321a191.png)

## 填充.ts

这主要用于向后兼容。

## 样式.css

这是项目所需的样式文件。

## 测试.ts

在这里，将处理用于测试项目的单元测试用例。

## tsconfig.app.json

这是在编译期间使用的，它具有运行应用程序所需的配置详细信息。

## tsconfig.spec.json

这有助于维护测试的详细信息。

## 打字.d.ts

它用于管理 TypeScript 定义。

## 文件结构

Angular 6 的开发的主要部分是在组件中完成的。组件基本上是与组件的 `.html` 文件交互的类，该文件显示在浏览器上。我们已经在前面的一章中看到了文件结构。文件结构具有应用程序组件，它由以下文件组成 -

*   `应用程序组件.css`
*   `应用程序组件.html`
*   `应用程序.组件.规格.ts`
*   `应用程序组件.ts`
*   `应用程序模块.ts`

上述文件是我们使用 `angular-cli` 命令创建新项目时默认创建的。

如果打开 `app.module.ts` 文件，它会包含一些导入的库以及一个分配给 `appcomponent` 的声明，如下所示 -

```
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

声明包括我们已经导入的 `AppComponent` 变量。这将成为父组件。

现在，`Angular-cli` 有一个命令来创建您自己的组件。但是，默认创建的应用程序组件将始终保留为父组件，而创建的下一个组件将形成子组件。

现在让我们运行命令来创建组件。

```
ng generate component new-cmp
```

当您在命令行中运行上述命令时，您将收到以下输出 -

```
D:\Node\Angular6App>ng generate component new-cmp
CREATE src/app/new-cmp/new-cmp.component.html (26 bytes)
CREATE src/app/new-cmp/new-cmp.component.spec.ts (629 bytes)
CREATE src/app/new-cmp/new-cmp.component.ts (272 bytes)
CREATE src/app/new-cmp/new-cmp.component.css (0 bytes)
UPDATE src/app/app.module.ts (398 bytes)
```

现在，如果我们检查文件结构，我们将在 `src/app` 文件夹下创建 `new-cmp` 新文件夹。

在 `new-cmp` 文件夹中创建以下文件 -

*   `new-cmp.component.css` - 创建新组件的 css 文件。
*   `new-cmp.component.html` - 创建 html 文件。
*   `new-cmp.component.spec.ts` - 这可用于单元测试。
*   `new-cmp.component.ts` - 在这里，我们可以定义模块、属性等。

更改将添加到 `app.module.ts` 文件中，如下所示 -

```
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';
import { NewCmpComponent } from './new-cmp/new-cmp.component';
// includes the new-cmp component we created
@NgModule({
   declarations: [
      AppComponent,
      NewCmpComponent // here it is added in declarations and will behave as a child component
   ],
   imports: [
      BrowserModule
   ],
   providers: [],
   bootstrap: [AppComponent] //for bootstrap the AppComponent the main app component is given.
})

export class AppModule { }
```

`new-cmp.component.ts` 文件生成如下 -

```
import { Component, OnInit } from '@angular/core'; // here angular/core is imported .
@Component({
   // this is a declarator which starts with @ sign. The component word marked in bold needs to be the same.
   selector: 'app-new-cmp', //
   templateUrl: './new-cmp.component.html', 
   // reference to the html file created in the new component.
   styleUrls: ['./new-cmp.component.css'] // reference to the style file.
})
export class NewCmpComponent implements OnInit {
   constructor() { }
   ngOnInit() {}
}
```

如果您看到上面的 `new-cmp.component.ts` 文件，它会创建一个名为 `NewCmpComponent` 的新类，该类实现 `OnInit`。它有一个构造函数和一个名为 `ngOnInit()` 的方法。`ngOnInit` 在类执行时默认被调用。

让我们检查一下流程是如何工作的。现在，默认创建的应用程序组件成为父组件。稍后添加的任何组件都将成为子组件。

当我们在浏览器中点击 url `http://localhost:4200/` 时，它首先执行 `index.html` 文件，如下所示 -

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>Angular 6 Application</title>
      <base href = "/">
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">
      <link rel = "icon" type = "image/x-icon" href = "favicon.ico">
   </head>
   <body>
      <app-root></app-root>
   </body>
</html>
```

上面是正常的html文件，我们在浏览器中看不到任何打印的内容。查看正文部分中的标签。

```
<app-root></app-root>
```

这是 Angular 默认创建的根标签。该标签在 `main.ts` 文件中具有引用。

```
import { enableProdMode } from '@angular/core';
import { platformBrowserDynamic } from '@angular/platform-browser-dynamic';
import { AppModule } from './app/app.module';
import { environment } from './environments/environment';
if (environment.production) {
   enableProdMode();
}
platformBrowserDynamic().bootstrapModule(AppModule);
```

`AppModule` 是从主父模块的 `app` 导入的，同样给 `bootstrap Module`，这使得 `appmodule` 加载。

现在让我们看看 `app.module.ts` 文件 -

```
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';
import { NewCmpComponent } from './new-cmp/new-cmp.component';
@NgModule({
   declarations: [
      AppComponent,
      NewCmpComponent
   ],
   imports: [
      BrowserModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})

export class AppModule { }
```

这里，`AppComponent` 是给定的名称，即存储应用程序引用的变量。`Component.ts` 和 `bootstrap` 一样。现在让我们看看 `app.component.ts` 文件。

```
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 6 Project!';
}
```

`Angular` 核心被导入并称为组件，并且在声明器中使用相同的内容：

```
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
```

在对选择器的声明符引用中，给出了 `templateUrl` 和 `styleUrl`。这里的选择器只不过是我们上面看到的放在 `index.html` 文件中的标签。

`AppComponent` 类有一个名为 `title` 的变量，该变量显示在浏览器中。

`@Component` 使用名为 `app.component.html` 的 `templateUrl`，如下所示 -

```
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
```

它只有 html 代码和大括号中的变量标题。它被替换为 `app.component.ts` 文件中存在的值。这称为绑定。我们将在后续章节中讨论绑定的概念。

现在我们已经创建了一个名为 `new-cmp` 的新组件。当运行命令创建新组件时，同样的内容会包含在 `app.module.ts` 文件中。

`app.module.ts` 具有对创建的新组件的引用。

现在让我们检查在 `new-cmp` 中创建的新文件。

### 新-cmp.component.ts

```
import { Component, OnInit } from '@angular/core';
@Component({
   selector: 'app-new-cmp',
   templateUrl: './new-cmp.component.html',
   styleUrls: ['./new-cmp.component.css']
})
export class NewCmpComponent implements OnInit {
   constructor() { }
   ngOnInit() {}
}
```

在这里，我们也必须导入核心。组件的引用在声明符中使用。

声明器具有名为 `app-new-cmp` 的选择器以及 `templateUrl` 和 `styleUrl`。

名为 `new-cmp.component.html` 的 .html 如下 -

```
<p>
   new-cmp works!
</p>
```

如上所示，我们有 html 代码，即 `p` 标签。样式文件是空的，因为我们目前不需要任何样式。但是当我们运行该项目时，我们没有看到与新组件相关的任何内容显示在浏览器中。现在让我们添加一些内容，稍后可以在浏览器中看到相同的内容。

选择器，即 `app-new-cmp` 需要添加到 `app.component.html` 文件中，如下所示 -

```
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<app-new-cmp></app-new-cmp>
```

添加 `<app-new-cmp></app-new-cmp>` 标签后，创建的新组件的 `.html` 文件中的所有内容都将与父组件数据一起显示在浏览器上。

让我们看看 `新的组件 .html` 文件和 `new-cmp.component.ts` 文件。

### `new-cmp.component.ts`

```typescript
import { Component, OnInit } from '@angular/core';
@Component({
   selector: 'app-new-cmp',
   templateUrl: './new-cmp.component.html',
   styleUrls: ['./new-cmp.component.css']
})
export class NewCmpComponent implements OnInit {
   newcomponent = "Entered in new component created";
   constructor() {}
   ngOnInit() { }
}
```

在该类中，我们添加了一个名为 `newcomponent` 的变量，其值为“`Entered in new component created`”。

上述变量绑定在`.new-cmp.component.html`文件中，如下所示：

```html
<p>
   {{newcomponent}}
</p>
<p>
   new-cmp works!
</p>
```

现在我们已经在应用程序中包含了`<app-new-cmp></app-new-cmp>`选择器。组件`.html`是父组件的`.html`，新组件`.html`文件 (`new-cmp.component.html`) 中的内容将显示在浏览器上，如下所示：

![使用选择器浏览器输出](img/456a90364240a19307bd078fdad35c73.png)

同样，我们可以根据我们的要求使用`app.component.html`文件中的选择器创建组件并链接相同的组件。

# Angular 6 - 模块

Angular 中的模块是指可以对与应用程序相关的组件、指令、管道和服务进行分组的地方。

如果您正在开发一个网站，页眉、页脚、左侧、中心和右侧部分将成为模块的一部分。

要定义模块，我们可以使用`NgModule`。当您使用 Angular-CLI 命令创建新项目时，默认情况下会在 `app.module.ts` 文件中创建 `ngmodule`，如下所示：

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

`NgModule` 需要按如下方式导入：

```typescript
import { NgModule } from '@angular/core';
```

`ngmodule` 的结构如下所示：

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

它以`@NgModule`开头，包含一个具有声明、导入、提供程序和引导程序的对象。

### 宣言

它是创建的组件数组。如果创建任何新组件，它将首先被导入，并且引用将包含在声明中，如下所示：

```typescript
declarations: [
   AppComponent,
   NewCmpComponent
]
```

### 进口

它是应用程序中需要使用的模块数组。它也可以被声明数组中的组件使用。例如，现在在 `@NgModule` 中我们看到导入的浏览器模块。如果您的应用程序需要表单，您可以包含该模块，如下所示：

```typescript
import { FormsModule } from '@angular/forms';
```

`@NgModule`中的导入将如下所示：

```typescript
imports: [
   BrowserModule,
   FormsModule
]
```

### 供应商

这将包括创建的服务。

### 引导程序

这包括用于启动执行的主应用程序组件。

# Angular 6 - 数据绑定

数据绑定可直接从 AngularJS、Angular 2,4 中使用，现在也可在 Angular 6 中使用。我们使用大括号进行数据绑定 - `{{}}`；这个过程称为插值。我们已经在前面的示例中看到了如何将值声明为变量 `title` 并在浏览器中打印相同的值。

`app.component.html`文件中的变量被称为`{{title}}`，`title`的值在`app.component.ts`文件中初始化，并在`app.component.html`中显示该值。

现在让我们在浏览器中创建月份的下拉列表。为此，我们在`app.component.ts`中创建了一个月份数组，如下所示：

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 6 Project!';
   // declared array of months.
   months = ["January", "Feburary", "March", "April", "May", 
            "June", "July", "August", "September",
            "October", "November", "December"];
}
```

上面显示的月份数组将显示在浏览器的下拉列表中。为此，我们将使用以下代码行：

```html
<!--The content below is only a placeholder and can be replaced. -->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select>
      <option *ngFor = "let i of months">{{i}}</option>
   </select>
</div>
```

我们已经创建了带有选项的普通选择标签。在选项中，我们使用了`for`循环。`for`循环用于迭代月份数组，这反过来将使用月份中存在的值创建选项标记。

Angular 中的语法是`*ngFor = "let i of months"`，为了获取月份值，我们将其显示在`{{i}}`中。

两个大括号有助于数据绑定。您在`app.component.ts`文件中声明变量，并且将使用大括号替换相同的变量。

让我们看看上面月份的数组在浏览器中的输出：

![在浏览器中输出月份的数组](img/91f4cdb31b76d7072a4f01c8853e3a93.png)

`app.component.ts`中设置的变量可以使用大括号与`app.component.html`绑定；例如，`{{}}`。

现在让我们根据条件在浏览器中显示数据。在这里，我们添加了一个变量并将值指定为 `true`。使用 `if` 语句，我们可以隐藏/显示要显示的内容。

### 例子

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 4 Project!';
   //array of months.
   months = ["January", "February", "March", "April",
            "May", "June", "July", "August", "September",
            "October", "November", "December"];
   isavailable = true;   //variable is set to true
}
```

```html
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select>
      <option *ngFor = "let i of months">{{i}}</option>
   </select>
</div>
<br/>
<div>
   <span *ngIf = "isavailable">Condition is valid.</span> 
  <!--over here based on if condition the text condition is valid is displayed. 
  If the value of isavailable is set to false it will not display the text.-->
</div>
```

### 输出

![使用 IF 语句输出](img/94a0acd11c7febdba82a9dc8cfd9cbff.png)

让我们使用 `IF THEN ELSE` 条件尝试上面的示例。

### 例子

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 4 Project!';
   //array of months.
   months = ["January", "February", "March", "April",
            "May", "June", "July", "August", "September",
            "October", "November", "December"];
   isavailable = false;
}
```

在本例中，我们将`isavailable`变量设置为 `false`。要打印`else`条件，我们必须创建 `ng-template`，如下所示：

```html
<ng-template #condition1>Condition is invalid</ng-template>
```

完整的代码如下所示：

```html
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select>
      <option *ngFor="let i of months">{{i}}</option>
   </select>
</div>
<br/>
<div>
   <span *ngIf = "isavailable; else condition1">Condition is valid.</span>
   <ng-template #condition1>Condition is invalid</ng-template>
</div>
```

`If`与 `else` 条件一起使用，使用的变量是`condition1`。相同的内容被分配为 `ng-template` 的 `id`，并且当 `available` 变量设置为 `false` 时，会显示文本 `Condition is invalid`。

以下屏幕截图显示了浏览器中的显示。

![使用 If-Else 条件输出](img/6728848567fcdefed1038870dfad4b8f.png)

现在让我们使用 `if then else` 条件。

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 4 Project!';
   //array of months.
   months = ["January", "February", "March", "April",
            "May", "June", "July", "August", "September",
            "October", "November", "December"];
   isavailable = true;
}
```

现在，我们将变量`isavailable`设置为 `true`。在 `html` 中，条件按以下方式编写：

```html
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
   Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select>
      <option *ngFor = "let i of months">{{i}}</option>
   </select>
</div>
<br/>
<div>
   <span *ngIf = "isavailable; then condition1 else condition2">Condition is valid.</span>
   <ng-template #condition1>Condition is valid</ng-template>
   <ng-template #condition2>Condition is invalid</ng-template>
</div>
```

如果变量为真，则`条件1`，否则`条件2`。现在，使用 `id` `#condition1` 和 `#condition2` 创建了两个模板。

浏览器中的显示如下：

![使用 IF 语句输出](img/94a0acd11c7febdba82a9dc8cfd9cbff.png)

# Angular 6 - 事件绑定

在本章中，我们将讨论事件绑定在 Angular 6 中的工作原理。当用户以键盘移动、鼠标单击或鼠标悬停的形式与应用程序交互时，它会生成一个事件。需要处理这些事件才能执行某种操作。这就是事件绑定发挥作用的地方。

让我们考虑一个例子来更好地理解这一点。

# Angular 6 - 模板

### 应用程序组件.html

```html
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select>
      <option *ngFor = "let i of months">{{i}}</option>
   </select>
</div>
<br/>
<div>
   <span *ngIf = "isavailable; then condition1 else condition2">
      Condition is valid.
   </span>
   <ng-template #condition1>Condition is valid</ng-template>
   <ng-template #condition2>Condition is invalid</ng-template>
</div>
<button (click)="myClickFunction($event)">
   Click Me
</button>
```

在`app.component.html`文件中，我们定义了一个按钮并使用单击事件向其添加了一个函数。以下是定义按钮并向其添加功能的语法。

```html
(click)="myClickFunction($event)"
```

该函数定义在`.ts`文件中：`app.component.ts`。

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 6 Project!';
   //array of months.
   months = ["January", "Feburary", "March", "April",
            "May", "June", "July", "August", "September",
            "October", "November", "December"];
   isavailable = true;
   myClickFunction(event) { 
      //just added console.log which will display the event details in browser on click of the button.
      alert("Button is clicked");
      console.log(event);
   }
}
```

单击按钮后，控件将转到函数`myClickFunction`并出现一个对话框，其中显示**按钮被单击**，如下图所示 -

![使用 myClickFunction 输出](img/87e00a5f6538c30b8f1776ecfb1ad134.png)

现在让我们将更改事件添加到下拉列表中。以下代码行将帮助您将更改事件添加到下拉列表中 -

```html
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select (change) = "changemonths($event)">
      <option *ngFor = "let i of months">{{i}}</option>
   </select>
</div>
<br/>
<div>
   <span *ngIf = "isavailable; then condition1 else condition2">
      Condition is valid.
   </span>
   <ng-template #condition1>Condition is valid</ng-template>
   <ng-template #condition2>Condition is invalid</ng-template>
</div>
<button (click) = "myClickFunction($event)">Click Me</button>
```

该函数在`app.component.ts`文件中声明-

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 6 Project!';
   //array of months.
   months = ["January", "Feburary", "March", "April",
            "May", "June", "July", "August", "September",
            "October", "November", "December"];
   isavailable = true;
   myClickFunction(event) {
      alert("Button is clicked");
      console.log(event);
   }
   changemonths(event) {
      console.log("Changed month from the Dropdown");
      console.log(event);
   }
}
```

控制台消息“**Changed Month from the Dropdown**”与事件一起显示在控制台中。

![从下拉菜单更改月份](img/1c875885c1e80d7de1c7ee2557949609.png)

当下拉列表中的值发生更改时，让我们在`app.component.ts`中添加一条警报消息，如下所示 -

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 6 Project!';
   //array of months.
   months = ["January", "February", "March", "April",
            "May", "June", "July", "August", "September",
            "October", "November", "December"];

   isavailable = true;
   myClickFunction(event) { 
      //just added console.log which will display the event details in browser 
      on click of the button.
      alert("Button is clicked");
      console.log(event);
   }
   changemonths(event) {
      alert("Changed month from the Dropdown");
   }
}
```

当下拉列表中的值更改时，将出现一个对话框，并显示以下消息 - “**从下拉列表更改月份**”。

![从 Dropdown2 更改月份](img/825b7dc1746cd56715f8a170c1416953.png)

**Angular 6**使用`<ng-template>`作为类似于 Angular 4 的标签，而不是Angular2 中使用的`<template>`。**Angular 4 将`<template>`更改为`<ng-template>`**的原因是`<template>`标签与 html `<template>`标准标签之间存在名称冲突。它将完全弃用。

现在让我们将模板与`if else`条件一起使用并查看输出。

### 应用程序组件.html

```html
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select (change) = "changemonths($event)" name = "month">
      <option *ngFor = "let i of months">{{i}}</option>
   </select>
</div>
<br/>
<div>
   <span *ngIf = "isavailable;then condition1 else condition2">Condition is valid.</span>
   <ng-template #condition1>Condition is valid from template</ng-template>
   <ng-template #condition2>Condition is invalid from template</ng-template>
</div>
<button (click) = "myClickFunction($event)">Click Me</button>
```

对于 Span 标记，我们添加了带有`else`条件的`if`语句，并将调用模板条件 1 和 else 条件 2。模板的调用方式如下 -

```html
<ng-template #condition1>Condition is valid from template</ng-template>
<ng-template #condition2>Condition is invalid from template</ng-template>
```

如果条件为真，则调用条件 1 模板，否则调用条件 2。

### 应用程序组件.ts

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 6 Project!';
   //array of months.
   months = ["January", "February", "March", "April",
      "May", "June", "July", "August", "September",
      "October", "November", "December"];
   isavailable = false;
   myClickFunction(event) {
      this.isavailable = false;
   }
   changemonths(event) {
      alert("Changed month from the Dropdown");
      console.log(event);
   }
}
```

浏览器中的输出如下 -

![应用程序组件.ts 输出](img/8129c1e977b92370f665e492391478eb.png)

变量`isavailable`为 false，因此打印了 condition2 模板。如果单击该按钮，将调用相应的模板。如果你检查浏览器，你会发现你永远不会在 dom 中获得 span 标签。下面的例子将帮助您理解这一点。

![检查浏览器](img/24e54fca601459a721944b9a42fadfc0.png)

如果你检查浏览器，你会发现 dom 没有 span 标签。它的dom模板中的条件无效。

下面这行html代码将帮助我们获取dom中的span标签。

```html
<!--The content below is only a placeholder and can be replaced.-->
<div style = "text-align:center">
   <h1>
      Welcome to {{title}}.
   </h1>
</div>
<div> Months :
   <select (change) = "changemonths($event)" name = "month">
      <option *ngFor = "let i of months">{{i}}</option>
   </select>
</div>
<br/>
<div>
   <span *ngIf = "isavailable; else condition2">Condition is valid.</span>
   <ng-template #condition1>Condition is valid from template</ng-template>
   <ng-template #condition2>Condition is invalid from template</ng-template>
</div>
<button (click)="myClickFunction($event)">Click Me</button>
```

如果我们删除 then 条件，我们会在浏览器中收到**“条件有效”**消息，并且 span 标签在 dom 中也可用。例如，在`app.component.ts`中，我们将`isavailable`变量设置为 true。

![app.component.ts 可用](img/15afac41e55c975d697feb96024477e1.png)

# Angular 6 - 指令

Angular 中的`Directives`是一个`js`类，声明为`@directive`。我们在 Angular 中有 3 个指令。下面列出了指令 -

## 组件指令

这些构成了主类，其中包含如何在运行时处理、实例化和使用组件的详细信息。

## 结构指令

结构指令主要处理 dom 元素的操作。结构指令在指令前有一个 * 符号。例如，`*ngIf`和`*ngFor`。

## 属性指令

属性指令用于更改 dom 元素的外观和Behave。您可以创建自己的指令，如下所示。

## 如何创建自定义指令？

在本节中，我们将讨论在组件中使用的自定义指令。自定义指令是我们创建的，不是标准的。让我们看看如何创建自定义指令。我们将使用命令行创建指令。使用命令行创建指令的命令是 -

```bash
ng g directive nameofthedirective
e.g
ng g directive changeText
```

这就是它在命令行中的显示方式

```bash
C:\projectA6\Angular6App>ng g directive changeText
CREATE src/app/change-text.directive.spec.ts (241 bytes)
CREATE src/app/change-text.directive.ts (149 bytes)
UPDATE src/app/app.module.ts (486 bytes)
```

创建上述文件，即`change-text.directive.spec.ts`和`change-text.directive.ts`，并更新`app.module.ts`文件。

# Angular 6 - 指令与管道

### 应用程序模块.ts

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppComponent } from './app.component';
import { NewCmpComponent } from './new-cmp/new-cmp.component';
import { ChangeTextDirective } from './change-text.directive';
@NgModule({
   declarations: [
      AppComponent,
      NewCmpComponent,
      ChangeTextDirective
   ],
   imports: [
      BrowserModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

`ChangeTextDirective`类包含在上述文件的声明中。该类也是从下面给出的文件导入的。

### 更改文本.指示

```typescript
import { Directive } from '@angular/core';
@Directive({
   selector: '[appChangeText]'
})
export class ChangeTextDirective {
   constructor() { }
}
```

上面的文件有一个指令，它还有一个选择器属性。无论我们在选择器中定义什么，它都必须在我们分配自定义指令的视图中匹配。

在`app.component.html`视图中，我们添加指令如下：

```html
<div style = "text-align:center">
   <span appChangeText >Welcome to {{title}}.</span>
</div>
```

我们将在`change-text.directive.ts`文件中写入更改，如下所示。

### 更改文本.directive.ts

```typescript
import { Directive, ElementRef} from '@angular/core';
@Directive({
   selector: '[appChangeText]'
})
export class ChangeTextDirective {
   constructor(Element: ElementRef) {
      console.log(Element);
      Element.nativeElement.innerText = "Text is changed by changeText Directive. ";
   }
}
```

在上面的文件中，有一个名为`ChangeTextDirective`的类和一个构造函数，该构造函数采用`ElementRef`类型的元素，这是必需的。该元素具有应用`更改文本`指令的所有详细信息。

我们添加了`console.log`元素。可以在浏览器控制台中看到相同的输出。元素的文本也发生了更改，如上所示。

现在，浏览器将显示以下内容。

![更改文本指令](img/91258d65ff60f3c1ce17b0c921bc08e8.png)

# Angular 6 - 管道

在本章中，我们将讨论 Angular 6 中的管道是什么。管道之前在 Angular1 中被称为过滤器，在 Angular 2 中被称为管道。

`|`的字符用于转换数据。以下是相同的语法：

```typescript
{{ Welcome to Angular 6 | lowercase}}
```

它接受整数、字符串、数组和日期作为输入，并用`|`分隔。转换为需要的格式并在浏览器中显示。

让我们考虑一些使用管道的示例。

在这里，我们要显示大写的文本。这可以使用管道来完成，如下所示。

在`app.component.ts`文件中，我们定义了`title`变量。

### 应用程序组件.ts

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 6 Project!';
}
```

以下代码行进入`app.component.html`文件。

```html
<b>{{title | uppercase}}</b><br/>
<b>{{title | lowercase}}</b>
```

浏览器显示如下图所示。

![大写小写](img/d7cfcea9937974f20fc7c448f1c90e80.png)

Angular 6 提供了一些内置管道。下面列出了管道：

*   `lowercase`管
*   `uppercase`管
*   `date`管
*   `currency`管道
*   `json`管道
*   `percent`管
*   `decimal`管道
*   `slice`管

我们已经看到了`lowercase`和`uppercase`的管道。现在让我们看看其他管道是如何工作的。

以下代码行将帮助我们在`app.component.ts`文件中定义所需的变量。

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 6 Project!';
   todaydate = new Date();
   jsonval = {name:'Rox', age:'25', address:{a1:'Mumbai', a2:'Karnataka'}};
   months = ["Jan", "Feb", "Mar", "April", "May", "Jun",
            "July", "Aug", "Sept", "Oct", "Nov", "Dec"];
}
```

我们将使用`app.component.html`文件中的管道。

```html
<!--The content below is only a placeholder and can be replaced.-->
<div style = "width:100%;">
   <div style = "width:40%;float:left;border:solid 1px black;">
      <h1>Uppercase Pipe</h1>
      <b>{{title | uppercase}}</b><br/>
      <h1>Lowercase Pipe</h1>
      <b>{{title | lowercase}}</b>
      <h1>Currency Pipe</h1>
      <b>{{6589.23 | currency:"USD"}}</b><br/>
      <b>{{6589.23 | currency:"USD":true}}</b> //Boolean true is used to get the sign of the currency.
      <h1>Date pipe</h1>
      <b>{{todaydate | date:'d/M/y'}}</b><br/>
      <b>{{todaydate | date:'shortTime'}}</b>
      <h1>Decimal Pipe</h1>
      <b>{{ 454.78787814 | number: '3.4-4' }}</b> // 3 is for main integer, 4 -4 are for integers to be displayed.
   </div>
</div>
```