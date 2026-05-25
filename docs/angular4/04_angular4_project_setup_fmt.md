# Angular 4 - 项目设置

AngularJS 基于模型视图控制器，而 Angular 2 基于组件结构。Angular 4 的工作结构与 Angular2 相同，但速度比 Angular2 更快。

Angular4 使用 TypeScript 2.2 版本，而 Angular 2 使用 TypeScript 1.8 版本。这带来了性能上的很大差异。

## 安装准备

为了安装 Angular 4，Angular 团队提出了 Angular CLI，它简化了安装过程。您需要运行一些命令来安装 Angular 4。

转至此站点 [https://cli.angular.io](https://cli.angular.io) 安装 Angular CLI。

![角度 CLI](img/7c0bdc76ae89585faf6016ff00d08418.png)

要开始安装，我们首先需要确保安装了最新版本的 Nodejs 和 npm。npm 包与 nodejs 一起安装。

访问 Nodejs 站点 [https://nodejs.org/en/](https://nodejs.org/en/)。

![下载 NodeJs](img/2b2a6736c7bc3bd3261189b2169b9ab6.png)

推荐用户使用最新版本的 Nodejs v6.11.0。已经拥有大于 4 的 nodejs 的用户可以跳过上述过程。安装 nodejs 后，您可以使用命令 `node -v` 在命令行中检查 node 的版本，如下所示 -

![命令提示符显示 v6.11.0](img/f262dc2e2b1eeaed3ef707ef95111638.png)

命令提示符显示 v6.11.0。一旦安装了 nodejs，npm 也会随之安装。

要检查 npm 的版本，请在终端中键入命令 `npm -v`。它将显示 npm 的版本，如下所示。

![npm-v-3.10.10](img/fc64c9c61bc9b0cf751f26e1ccc9817b.png)

npm 的版本是 3.10.10。

## 安装 Angular CLI

现在我们已经安装了 Nodejs 和 npm，让我们运行 Angular cli 命令来安装 Angular 4。您将在网页上看到以下命令 -

```
npm install -g @angular/cli //command to install angular 4

ng new Angular 4-app // name of the project

cd my-dream-app

ng serve
```

让我们从命令行中的第一个命令开始，看看它是如何工作的。

首先，我们将创建一个空目录，在其中运行 Angular CLI 命令。

![Angular CLI 安装步骤1](img/8eb9955674887b316212e408cdf90509.png)

输入上述命令来安装 Angular 4。安装过程将开始，需要几分钟才能完成。

![Angular CLI 安装步骤2](img/3a977cd31a611d18ba702b0dc3278aee.png)

上述命令安装完成后，将出现以下命令提示符 -

![Angular CLI 安装步骤3](img/4b6fa264c7b4c5183fae905b09752290.png)

我们创建了一个空文件夹 `ProjectA4` 并安装了 Angular CLI 命令。我们还使用 `-g` 全局安装 Angular CLI。现在，您可以在任何目录或文件夹中创建 Angular 4 项目，并且不必明智地安装 Angular CLI 项目，因为它全局安装在您的系统上，您可以从任何目录使用它。

现在让我们检查 Angular CLI 是否已安装。要检查安装情况，请在终端中运行以下命令 -

```
ng -v
```

![Angular CLI安装步骤4](img/f855f1fac13d6234872b106479042762.png)

我们得到了 `@angular/cli` 版本，目前是 1.2.0。运行的节点版本是 6.11.0，还有操作系统详细信息。上面的详细信息告诉我们，我们已经成功安装了 Angular cli，现在我们准备开始我们的项目了。

## 创建 Angular 项目

我们现在已经安装了 Angular 4。现在让我们在 Angular 4 中创建我们的第一个项目。要在 Angular 4 中创建项目，我们将使用以下命令 -

```
ng new projectname
```

我们将项目命名为 `ng new Angular 4-app`。

现在让我们在命令行中运行上述命令。

![Angular CLI 安装步骤 5](img/d1c2bbf6e6b72e17f07c4931eb644ab4.png)

项目 `Angular 4-app` 已成功创建。它会安装我们的项目在 Angular 4 中运行所需的所有必需包。现在让我们切换到创建的项目，该项目位于 `Angular 4-app` 目录中。在命令行中更改目录 - `cd Angular 4-app`。

我们将使用 Visual Studio Code IDE 来处理 Angular 4；您可以使用任何 IDE，即 Atom、WebStorm 等。

要下载 Visual Studio Code，请访问 [https://code.visualstudio.com/](https://code.visualstudio.com/) 并单击 **“下载 Windows 版”**。

![视觉工作室代码](img/92145b3272b30808d5f73edbf7a178fd.png)

单击 **“下载 Windows 版”** 以安装 IDE 并运行安装程序以开始使用 IDE。

编辑器如下所示 -

![Angular CLI 编辑器](img/4f396516187a98e1acfcdc5bf9a7dc18.png)

我们还没有启动任何项目。现在让我们看看使用 angular-cli 创建的项目。

![Angular 4 应用项目](img/43e06c911803e43fdf2b245bcd2b959d.png)

我们将考虑 `Angular 4-app` 项目。让我们打开 Angular 4 应用程序并查看文件夹结构。

![文件夹结构](img/c270d3ff87454e24a4d944b99f729e54.png)

现在我们已经有了项目的文件结构，让我们使用以下命令编译我们的项目 -

```
ng serve
```

`ng serve` 命令构建应用程序并启动 Web 服务器。

![ng 服务命令](img/447b1afb8f688369aad3b994e9c0d571.png)

![ngserve 命令启动服务器](img/ad3f583b7e99945963156ac22a63c146.png)

Web 服务器在端口 4200 上启动。在浏览器中键入 url `http://localhost:4200/` 并查看输出。项目编译完成后，您将收到以下输出 -

![服务器在端口 4200 上启动](img/8598644f9f5fef7b32312f46b19cde51.png)

在浏览器中运行 `http://localhost:4200/` 后，您将被定向到以下屏幕 -

![角度应用程序](img/082ab4e2cc9f9f75671348f73d2a6310.png)

现在让我们进行一些更改以显示以下内容 -

“欢迎来到 Angular 4 项目”

![Angular 4 项目](img/abdafc53c0171f529c0c32d08eacf5a6.png)

我们对文件进行了更改 - `app.component.html` 和 `app.component.ts`。我们将在后续章节中对此进行更多讨论。

## 项目配置与结构

让我们完成项目设置。如果您看到我们使用了端口 4200，这是 Angular-cli 在编译时使用的默认端口。如果您愿意，可以使用以下命令更改端口 -

```
ng serve --host 0.0.0.0 –port 4205
```

Angular 4 应用程序文件夹具有以下 **文件夹结构** -

*   `e2e` - 端到端测试文件夹。e2e 主要用于集成测试，有助于确保应用程序正常运行。
*   `node_modules` - 安装的 npm 包是 node_modules。您可以打开该文件夹并查看可用的包。
*   `src` - 该文件夹是我们使用 Angular 4 处理项目的位置。

Angular 4 应用程序文件夹具有以下 **文件结构** -

*   `.angular-cli.json` - 它基本上包含项目名称、cli 版本等。
*   `.editorconfig` - 这是编辑器的配置文件。
*   `.gitignore` - 应将 `.gitignore` 文件提交到存储库中，以便与克隆存储库的任何其他用户共享忽略规则。
*   `karma.conf.js` - 用于通过 Protractor 进行单元测试。`karma.conf.js` 文件中提供了该项目所需的所有信息。
*   `package.json` - `package.json` 文件告诉您运行 `npm install` 时哪些库将安装到 `node_modules` 中。

目前，如果您在编辑器中打开该文件，您将看到其中添加了以下模块。

```
"@angular/animations": "^4.0.0",
"@angular/common": "^4.0.0",
"@angular/compiler": "^4.0.0",
"@angular/core": "^4.0.0",
"@angular/forms": "^4.0.0",
"@angular/http": "^4.0.0",
"@angular/platform-browser": "^4.0.0",
"@angular/platform-browser-dynamic": "^4.0.0",
"@angular/router": "^4.0.0",
```

如果您需要添加更多库，可以在此处添加这些库并运行 `npm install` 命令。

*   `protractor.conf.js` - 这是应用程序所需的测试配置。
*   `tsconfig.json` - 这基本上包含编译期间所需的编译器选项。
*   `tslint.json` - 这是配置文件，其中包含编译时要考虑的规则。

`src` 文件夹是主文件夹，其 **内部具有不同的文件结构**。

### 应用程序

它包含下述文件。这些文件默认由 `angular-cli` 安装。

*   `app.module.ts` - 如果打开该文件，您将看到代码引用了导入的不同库。`angular-cli` 使用这些默认库进行导入 – `Angular/core`、`平台浏览器`。名称本身就解释了库的用法。

它们被导入并保存到 `声明`、`导入`、`提供者` 和 `引导` 等变量中。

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

`声明` - 在声明中，存储对组件的引用。`App` 组件是每当启动新项目时创建的默认组件。我们将在不同的部分学习如何创建新组件。

`导入` - 这将导入如上所示的模块。目前，`BrowserModule` 是从 `@angular/platform-browser` 导入的导入的一部分。

`提供者` - 这将引用创建的服务。该服务将在后续章节中讨论。

`bootstrap` - 这引用了创建的默认组件，即 `AppComponent`。

*   `app.component.css` - 您可以在这里编写您的 `css` 结构。现在，我们已经向 `div` 添加了背景颜色，如下所示。

```css
.divdetails{
   background-color: #ccc;
}
```

*   `app.component.html` - `html` 代码将在此文件中可用。

```html
<!--The content below is only a placeholder and can be replaced.-->
<div class = "divdetails">
   <div style = "text-align:center">
      <h1>
         Welcome to {{title}}!
      </h1>
      <img width = "300" src = "data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNv
      ZGluZz0idXRmLTgiPz4NCjwhLS0gR2VuZXJhdG9yOiBBZG9iZSBJbGx1c3RyYXRvciAxOS4xLjAsIFNWRyBFe
      HBvcnQgUGx1Zy1JbiAuIFNWRyBWZXJzaW9uOiA2LjAwIEJ1aWxkIDApICAtLT4NCjxzdmcgdmVyc2lvbj0iMS4
      xIiBpZD0iTGF5ZXJfMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB4bWxuczp4bGluaz0iaH
      R0cDovL3d3dy53My5vcmcvMTk5OS94bGluayIgeD0iMHB4IiB5PSIwcHgiDQoJIHZpZXdCb3g9IjAgMCAyNTAg
      MjUwIiBzdHlsZT0iZW5hYmxlLWJhY2tncm91bmQ6bmV3IDAgMCAyNTAgMjUwOyIgeG1sOnNwYWNlPSJwcmVzZXJ2
      ZSI+DQo8c3R5bGUgdHlwZT0idGV4dC9jc3MiPg0KCS5zdDB7ZmlsbDojREQwMDMxO30NCgkuc3Qxe2ZpbGw6I0M
      zMDAyRjt9DQoJLnN0MntmaWxsOiNGRkZGRkY7fQ0KPC9zdHlsZT4NCjxnPg0KCTxwb2x5Z29uIGNsYXNzPSJzdD
      AiIHBvaW50cz0iMTI1LDMwIDEyNSwzMCAxMjUsMzAgMzEuOSw2My4yIDQ2LjEsMTg2LjMgMTI1LDIzMCAxMjUsMj
      MwIDEyNSwyMzAgMjAzLjksMTg2LjMgMjE4LjEsNjMuMiAJIi8+DQoJPHBvbHlnb24gY2xhc3M9InN0MSIgcG9pbn
      RzPSIxMjUsMzAgMTI1LDUyLjIgMTI1LDUyLjEgMTI1LDE1My40IDEyNSwxNTMuNCAxMjUsMjMwIDEyNSwyMzAgMj
      AzLjksMTg2LjMgMjE4LjEsNjMuMiAxMjUsMzAgCSIvPg0KCTxwYXRoIGNsYXNzPSJzdDIiIGQ9Ik0xMjUsNTIuMU
      w2Ni44LDE4Mi42aDBoMjEuN2gwbDExLjctMjkuMmg0OS40bDExLjcsMjkuMmgwaDIxLjdoMEwxMjUsNTIuMUwxMj
      UsNTIuMUwxMjUsNTIuMUwxMjUsNTIuMQ0KCQlMMTI1LDUyLjF6IE0xNDIsMTM1LjRIMTA4bDE3LTQwLjlMMTQyLD
      EzNS40eiIvPg0KPC9nPg0KPC9zdmc+DQo=">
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
            <a target="_blank" href="http://angularjs.blogspot.ca/">Angular blog</a>
         </h2>
      </li>
   </ul>
</div>
```

这是当前项目创建时可用的默认 `html` 代码。

*   `app.component.spec.ts` - 这些是自动生成的文件，其中包含源组件的单元测试。

*   `app.component.ts` - 组件的类在此处定义。您可以在 `.ts` 文件中对 `html` 结构进行处理。处理将包括连接数据库、与其他组件交互、路由、服务等活动。

文件的结构如下：

```typescript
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

您可以在此文件夹中保存您的图像、`js` 文件。

### 环境

此文件夹包含生产或开发环境的详细信息。该文件夹包含两个文件。

*   `环境.产品.ts`
*   `环境.ts`

这两个文件都详细说明了最终文件是否应在生产环境或开发环境中编译。

`Angular 4` 应用程序文件夹的附加文件结构包括以下内容：

### 图标.ico

该文件通常位于网站的根目录中。

### 索引.html

这是浏览器中显示的文件。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>HTTP Search Param</title>
      <base href = "/">
      <link href = "https://fonts.googleapis.com/icon?family=Material+Icons" rel="stylesheet">
      <link href = "https://fonts.googleapis.com/css?family=Roboto|Roboto+Mono" rel="stylesheet">
      <link href = "styles.c7c7b8bf22964ff954d3.bundle.css" rel="stylesheet">
      <meta name = "viewport" content="width=device-width, initial-scale=1">
      <link rel = "icon" type="image/x-icon" href="favicon.ico">
   </head>

   <body>
      <app-root></app-root>
   </body>
</html>
```

主体有 `<app-root></app-root>`。这是在 `app.component.ts` 文件中使用的选择器，并将显示 `app.component.html` 文件中的详细信息。

### 主要.ts

`main.ts` 是我们开始项目开发的文件。首先导入我们需要的基本模块。现在，如果您看到 `Angular/Core`、`Angular/platform-browser-dynamic`、`app.module` 和 `环境` 是在 `Angular-CLI` 安装和项目设置过程中默认导入的。

```typescript
import { enableProdMode } from '@angular/core';
import { platformBrowserDynamic } from '@angular/platform-browser-dynamic';

import { AppModule } from './app/app.module';
import { environment } from './environments/environment';

if (environment.production) {
   enableProdMode();
}
platformBrowserDynamic().bootstrapModule(AppModule);
```

`platformBrowserDynamic().bootstrapModule(AppModule)` 具有父模块引用 `AppModule`。因此，当它在浏览器中执行时，调用的文件是 `index.html`。`Index.html` 内部引用 `main.ts`，当以下代码执行时，它调用父模块，即 `AppModule`：

```typescript
platformBrowserDynamic().bootstrapModule(AppModule);
```

当 `AppModule` 被调用时，它会调用 `app.module.ts`，后者根据 `boostrap` 进一步调用 `AppComponent`，如下所示：

```typescript
bootstrap: [AppComponent]
```

在 `app.component.ts` 中，有一个 `选择器：app-root`，它在 `index.html` 文件中使用。这将显示 `app.component.html` 中存在的内容。

以下内容将显示在浏览器中：

![应用模块](img/cf3f5b4e66eac244895a91835321a191.png)

### 填充.ts

这主要用于向后兼容。

### 样式.css

这是项目所需的样式文件。

### 测试.ts

在这里，将处理用于测试项目的单元测试用例。

### tsconfig.app.json

这是在编译期间使用的，它具有运行应用程序所需的配置详细信息。

### tsconfig.spec.json

这有助于维护测试的详细信息。

### 打字.d.ts

它用于管理 `TypeScript` 定义。

最终的文件结构如下：

![最终文件结构](img/bc5e6be86594cace877af0bccea262c9.png)