# Angular 2 - 你好世界

## 开始使用

有多种方法可以开始您的第一个 Angular JS 应用程序。

*   一种方法是从头开始做所有事情，这是最困难的方法，但不是首选方法。由于存在许多依赖性，因此很难进行此设置。
*   另一种方法是使用 Angular Github 上的快速入门。这包含开始所需的代码。这通常是所有开发人员都会选择的，这也是我们将在 Hello World 应用程序中展示的内容。
*   最后一种方法是使用 Angular CLI。我们将在单独的章节中详细讨论这一点。

以下是通过 github 启动并运行示例应用程序的步骤。

### 步骤 1

访问 github url - [https://github.com/angular/quickstart](https://github.com/angular/quickstart)

![github](img/7b89bff82f0f3c50c8f61692fdcd0249.png)

### 步骤 2

转到命令提示符，创建一个项目目录。这可以是一个空目录。在我们的示例中，我们创建了一个名为 Project 的目录。

### 步骤 3

接下来，在命令提示符中，转到此目录并发出以下命令以在本地系统上克隆 github 存储库。您可以通过发出以下命令来做到这一点 -

```bash
git clone https://github.com/angular/quickstart Demo
```

![快速开始](img/941fcbb6a55f918c946fb6ed0e18c8a1.png)

这将在您的本地计算机上创建一个示例 Angular JS 应用程序。

### 步骤 4

在 Visual Studio 代码中打开代码。

![开放代码](img/f29e8d38728e7b418bb9bbc0ad3ce0b8.png)

### 步骤 5

再次转到命令提示符并在项目文件夹中发出以下命令 -

```bash
npm install
```

这将安装 Angular JS 应用程序运行所需的所有必要包。

![NPM安装](img/91d6ffd884e499d425f1637bcfd64149.png)

完成后，您应该看到一个包含所有依赖项的树结构。

![树结构](img/8433554c363cf2e69325888660277379.png)

### 步骤 6

转到文件夹 `Demo → src → app → app.component.ts`。找到以下代码行 -

```typescript
import { Component } from '@angular/core';

@Component ({
   selector: 'my-app',
   template: `<h1>Hello {{name}}</h1>`,
})
export class AppComponent  { name = 'Angular'; }
```

并将 `Angular` 关键字替换为 `World`，如下所示 -

```typescript
import { Component } from '@angular/core';

@Component ({
   selector: 'my-app',
   template: `<h1>Hello {{name}}</h1>`,
})
export class AppComponent  { name = 'World'; }
```

还有其他文件是作为 Angular 2 应用程序项目创建的一部分而创建的。目前，您无需担心其他代码文件，因为这些文件都包含在您的 Angular 2 应用程序中，并且无需针对 Hello World 应用程序进行更改。

我们将在后续章节中详细讨论这些文件。

**注意** - Visual Studio Code 将自动编译所有文件并为所有打字稿文件创建 JavaScript 文件。

### 步骤 7

现在转到命令提示符并发出命令 `npm start`。这将导致 Node 包管理器启动一个精简版 Web 服务器并启动您的 Angular 应用程序。

![角度应用](img/970c19f8efb984e2c9694783d27b5df0.png)

![精简版服务器](img/d08c8b517227065ef42de0e1afa6b5f6.png)

Angular JS 应用程序现在将在浏览器中启动，您将在浏览器中看到“Hello World”，如以下屏幕截图所示。

![你好世界](img/a9f33998ca229c4cb3e395c10e8478d1.png)

## 部署

本主题重点介绍上述 Hello world 应用程序的部署。由于这是一个 Angular JS 应用程序，因此它可以部署到任何平台上。您的开发可以在任何平台上进行。

在本例中，它将在 Windows 上使用 Visual Studio 代码。现在让我们看看两个部署选项。

### 在 Windows 上的 NGNIX 服务器上部署

请注意，您可以使用任何平台上的任何 Web 服务器来托管 Angular JS 应用程序。在本例中，我们将以 NGNIX 为例，它是一种流行的 Web 服务器。

#### 步骤 1

从以下网址下载 NGNIX Web 服务器：[http://nginx.org/en/download.html](https://nginx.org/en/download.html)

![nginx](img/dd96c297da1c82f047f9893ae332ad8e.png)

#### 步骤 2

解压下载的 zip 文件后，运行 `nginx` exe 组件，这将使 Web 服务器在后台运行。然后您就可以通过 url 访问主页 – `http://localhost`

![下载](img/9b7208a1d1f534798618da592c04acf7.png)

#### 步骤 3

转到 Windows 资源管理器中的 Angular JS 项目文件夹。

#### 步骤 4

复制 `Project → Demo → node_modules` 文件夹。

![演示](img/d01bdc1d3ae37cfc5c73a3df7e9bfbc3.png)

#### 步骤 5

复制 `Project → Demo → src` 文件夹中的所有内容。

![源文件夹](img/27226b65e521f4a8594f63dfa9f4f4a9.png)

#### 步骤 6

将所有内容复制到 `nginx/html` 文件夹。

![HTML文件夹](img/6b12ca7b7bf01fcc8404dc7e00ebf439.png)

现在转到 URL - `http://localhost`，您实际上将看到 hello world 应用程序，如以下屏幕截图所示。

![你好世界应用程序](img/a36b501cf4a306c338a8ff33d99ef163.png)

### 在 Ubuntu 上设置

现在让我们看看如何将相同的 hello world 应用程序托管到 Ubuntu 服务器上。

#### 步骤 1

在 Ubuntu 服务器上发出以下命令来安装 `nginx`。

```bash
apt-get update
```

上述命令将确保系统上的所有软件包都是最新的。

![最新的软件包](img/b595cc6d4f8f3b0484f1b2afa0844399.png)

完成后，系统应该是最新的。

![系统是最新的](img/d155a35691c835b9d4a8bad366f9f40b.png)

#### 步骤 2

现在，通过发出以下命令在 Ubuntu 服务器上安装 `GIT`。

```bash
sudo apt-get install git
```

![Ubuntu 上的 html GIT](img/d4a1e13ce4788fa6b04e37afd2c41191.png)

完成后，`GIT` 将安装在系统上。

![已安装 GIT](img/bdc5063712174049f4e2958535e2243a.png)

#### 步骤 3

要检查 `git` 版本，请发出以下命令。

```bash
sudo git –version
```

![git版本](img/caf1629f8dc54d1f1773782c09fbcc92.png)

#### 步骤 4

安装 `npm`，它是 Ubuntu 上的节点包管理器。为此，请发出以下命令。

```bash
sudo apt-get install npm
```

![安装 npm](img/e7c71f7a02d310244089f7debc0c6f04.png)

完成后，`npm` 将安装在系统上。

![已安装 npm](img/ad8b0ca664d89f7e8b8e812f8ab4b1ec.png)

#### 步骤 5

要检查 `npm` 版本，请发出以下命令。

```bash
sudo npm -version
```

![检查版本](img/2cd3000bd3986deb7b88753221a0f7f3.png)

#### 步骤 6

接下来，安装 `nodejs`。这可以通过以下命令来完成。

```bash
sudo npm install nodejs
```

![Nodejs](img/351dd2aea272fb40981158cae5b0ebbb.png)

#### 步骤 7

要查看 Node.js 的版本，只需发出以下命令。

```bash
sudo nodejs –version
```

![Nodejs 命令](img/90c216546e3f716a008bd1bbc6fac215.png)

#### 步骤 8

创建项目文件夹并使用以下 `git` 命令下载 github 入门项目。

```bash
git clone https://github.com/angular/quickstart Demo
```

![吉特中心](img/19237470c237eb6249905d79d2448356.png)

这将下载本地系统上的所有文件。

![本地系统](img/58a1a099c7cf4d06173db258931e7a1b.png)

您可以浏览该文件夹以查看文件已从 github 成功下载。

![导航](img/ef9cb8ab29faae0c0b202801bef0d519.png)

#### 步骤 9

接下来为 `npm` 发出以下命令。

```bash
npm install
```

这将安装 Angular JS 应用程序运行所需的所有必要包。

![Angular JS 应用程序](img/175913d99e8ca2a8037eb349c9d34487.png)

完成后，您将看到系统上安装的所有依赖项。

![所有依赖项](img/7e55328ee3834fbfce6310fbdb3eec12.png)

#### 步骤 10

转到文件夹 `Demo → src → app → app.component.ts`。如果需要，请使用 `vim` 编辑器。找到以下代码行 -

```typescript
import { Component } from '@angular/core';

@Component ({
   selector: 'my-app',
   template: '<h1>Hello {{name}}</h1>';
})
export class AppComponent { name = 'Angular'; }
```

并将 `Angular` 关键字替换为 `World`，如以下代码所示。

```typescript
import { Component } from '@angular/core';

@Component ({
   selector: 'my-app',
   template: '<h1>Hello {{name}}</h1>';
})
export class AppComponent { name = 'World'; }
```

![应用程序](img/0288719f90b0b14a27dd349593a47e90.png)

还有其他文件是作为 Angular 2 应用程序项目创建的一部分而创建的。目前，您无需担心其他代码文件，因为它们已作为 Angular 2 应用程序的一部分包含在内，并且无需针对 Hello World 应用程序进行更改。

我们将在后续章节中详细讨论这些文件。

#### 步骤 11

接下来，安装可用于运行 Angular 2 应用程序的精简版服务器。您可以通过发出以下命令来做到这一点 -

```bash
sudo npm install –save-dev lite-server
```

![保存开发](img/b7568c36f257070349ceb3b6167e0df4.png)

完成后，您将看到完成状态。您无需担心这些警告。

![警告](img/66443a5d2a74ccfb4ab6ffae8e49c81f.png)

#### 步骤 12

通过以下命令创建指向节点文件夹的符号链接。这有助于确保节点包管理器可以找到 Nodejs 安装。

```bash
sudo ln -s /usr/bin/nodejs /usr/bin/node
```

![节点](img/d98ad972257859c1531dd6eeecc810b2.png)

#### 步骤 13

现在是时候通过 `npm start` 命令启动 Angular 2 应用程序了。这将首先构建文件，然后在前面步骤中安装的 `lite` 服务器中启动 Angular 应用程序。

发出以下命令 -

```bash
sudo npm start
```

![npm 启动](img/007e26c468f57003fc568ea1394846a2.png)

完成后，您将看到 URL。

![网址](img/f770158843647d66013e1862f1d4a47b.png)

如果您访问该 URL，您现在将看到 Angular 2 应用程序正在加载浏览器。

![应用程序加载](img/bd60573728d4192a59f0b3b3fc2e6e9a.png)

### 在 Ubuntu 上部署 nginx

**注意** - 您可以使用任何平台上的任何 Web 服务器来托管 Angular JS 应用程序。在本例中，我们将以 NGNIX 为例，它是一种流行的 Web 服务器。

#### 步骤 1

在 Ubuntu 服务器上发出以下命令，将 `nginx` 安装为 Web 服务器。

```bash
sudo apt-get update
```

此命令将确保系统上的所有软件包都是最新的。

![命令确保](img/8cd71087c7406d7c2011fc34ae0af5be.png)

完成后，系统应该是最新的。

![一旦完成](img/7dc8a266589619a2f5ae22b596dbe523.png)

#### 步骤 2

现在发出以下命令来安装 `nginx`。

```bash
apt-get install nginx
```

![安装nginx](img/621bf76554b17f401b46ec69f8cc1be1.png)

完成后，`nginx` 将在后台运行。

![背景](img/d8da098e8a5e328b011782be5e792fc6.png)

#### 步骤 3

运行以下命令以确认 `nginx` 服务正在运行。

```bash
ps –ef | grep nginx
```

![nginx 服务](img/987f7e84663df7bd834b8741594328a8.png)

现在默认情况下，`nginx` 的文件存储在 `/var/www/html` 文件夹中。因此，请授予将 Hello World 文件复制到此位置所需的权限。

#### 步骤 4

发出以下命令。

```bash
sudo chmod 777 /var/www/html
```

![发出命令](img/c04fec30309bfe52b40cf9765ca13b12.png)

#### 步骤 5

使用任何方法复制文件，将项目文件复制到 `/var/www/html` 文件夹。

![方法](img/8121300c2aaeef49378fda6d33b4f023.png)

现在，如果您浏览 URL - `http://192.168.1.200/index.html`，您将找到 Hello world Angular JS 应用程序。

![关联](img/e2c9bc9ae79b500c10e64e3920ee5764.png)