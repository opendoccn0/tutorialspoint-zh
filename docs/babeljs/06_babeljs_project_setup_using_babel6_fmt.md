# BabelJS - 使用 Babel 6 进行项目设置

在本章中，我们将看到如何在我们的项目中使用 `babeljs`。我们将使用 `nodejs` 创建一个项目并使用 `http` 本地服务器来测试我们的项目。

## 创建项目设置

在本节中，我们将学习如何创建项目设置。

创建一个新目录并运行以下命令来创建项目：

```
npm init
```

### 输出

执行后，上述命令会生成以下输出：

![Npm 初始化输出](img/5f61d0302f295c7af79371b2e31e9201.png)

以下是创建的 `package.json`：

![包 Json 创建](img/f8855be51a1be87e3e1642e0cb09374b.png)

我们将安装开始使用 `babeljs` 所需的软件包。我们将执行以下命令来安装 `babel-cli`、`babel-core`、`babel-preset-es2015`。

```
npm install babel-cli babel-core babel-preset-es2015 --save-dev
```

### 输出

执行后，上述命令会生成以下输出：

![Npm 安装输出](img/b9ad5366f1bd633799e041f9ce687ae5.png)

`package.json` 更新如下：

![包 Json 更新](img/c9de6d60d97f4ab9ce7f2dad823a5c89.png)

我们需要 `http` 服务器来测试 `js` 文件。执行以下命令安装 `http` 服务器：

```
npm install lite-server --save-dev
```

我们在 `package.json` 中添加了以下详细信息：

![安装http服务器](img/a0c7621058a63ebc154482467b1fed71.png)

在脚本中，`Babel` 负责从 `src` 文件夹转译 `script.js` 并将其保存在名为 `script.bundle.js` 的 `dev` 文件夹中。我们在 `package.json` 中添加了完整的命令来编译我们想要的代码。此外，还添加了 `build`，这将启动 `lite-server` 来测试更改。

`src/scripts.js` 的 `JavaScript` 如下：

```
class Student {
   constructor(fname, lname, age, address) {
      this.fname = fname;
      this.lname = lname;
      this.age = age;
      this.address = address;
   }

   get fullname() {
      return this.fname +"-"+this.lname;
   }
}
```

我们在 `index.html` 中调用了转译脚本，如下所示：

```
<html>
   <head></head>
   <body>
      <script type="text/javascript" src="dev/scripts.bundle.js?a=11"></script>
      <h1 id="displayname"></h1>
      <script type="text/javascript">
         var a = new Student("Siya", "Kapoor", "15", "Mumbai");
         var studentdet = a.fullname;
         document.getElementById("displayname").innerHTML = studentdet;
      </script>
   </body>
</html>
```

我们需要运行以下命令，该命令将调用 `babel` 并编译代码。该命令将从 `package.json` 调用 `Babel`：

```
npm run babel
```

![呼叫巴别塔](img/a8714c7539459d55ee630ec33f0b419a.png)

`scripts.bundle.js` 是在 `dev` 文件夹中创建的新 `js` 文件：

![新建js文件](img/853fd3b05217d1d43422ba1630132a32.png)

`dev/scripts.bundle.js` 的输出如下：

```
"use strict";

var _createClass = function () {
   function defineProperties(target, props) {
      for (var i = 0; i < props.length; i++) {
         var descriptor = props[i];
         descriptor.enumerable = descriptor.enumerable || false;
         descriptor.configurable = true;
         if ("value" in descriptor) descriptor.writable = true;
         Object.defineProperty(target, descriptor.key, descriptor); 
      }
   }
   return function (Constructor, protoProps, staticProps) {
      if (protoProps) defineProperties(Constructor.prototype, protoProps);
      if (staticProps) defineProperties(Constructor, staticProps);
      return Constructor; 
   };
}();

function _classCallCheck(instance, Constructor) { 
   if (!(instance instanceof Constructor)) {
      throw new TypeError("Cannot call a class as a function");
   }
}

var Student = function () {
   function Student(fname, lname, age, address) {
      _classCallCheck(this, Student);

      this.fname = fname;
      this.lname = lname;
      this.age = age;
      this.address = address;
   }

   _createClass(Student, [{
      key: "fullname",
      get: function get() {
         return this.fname + "-" + this.lname;
      }
   }]);

   return Student;
}();
```

现在让我们运行以下命令来启动服务器：

```
npm run build
```

当命令运行时，它将在浏览器中打开 `url`：

![Npm 通用运行](img/6fb3a93f90aa41be956dbd6d14d0bcd6.png)

### 输出

上述命令生成以下输出：

![Npm 通用运行输出](img/0511f3264596cf56c338796641b15a33.png)