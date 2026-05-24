# Aurelia - 依赖注入

* * *

在本章中，您将学习如何使用 Aurelia 依赖注入库。

首先，我们需要在**src文件夹中创建新文件****dependency-test.js**。在此文件中，我们将创建一个简单的类**DependencyTest**。该类稍后将作为依赖项注入。

 ****## src/dependency-test.js

```
export class DependencyTest {
   constructor() {
      this.test = "Test is succesfull!!!";
   }
}

```

## 注入

在我们的**app.js**文件中，我们导入上面创建的**注入**库和**DependencyTest类。**为了注入类，我们使用**@inject()**函数。我们的**App**类只会将其记录到开发人员控制台。

```
import {inject} from 'aurelia-framework';
import {DependencyTest} from './dependency-test';

@inject(DependencyTest)

export class App {
   constructor(DependencyTest) {
      console.log(DependencyTest);
   }
}

```

我们可以检查控制台看到**DependencyTest**类已被注入。

![Aurelia 依赖注入日志](img/bdf98029b7640b26dcb82b496cfcffaf.png)

下一章将提供更多 Aurelia 依赖注入的示例。****