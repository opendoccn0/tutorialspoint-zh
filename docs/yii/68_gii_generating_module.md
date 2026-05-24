# Gii - 生成模块

* * *

让我们看看如何生成模块。

**步骤 1** - 要生成模块，请打开模块生成界面并填写表格。

![模块生成器](img/ef248cc258e591d7ec390c36b1c33ab6.png)

**步骤 2** - 然后，单击“预览”按钮和“生成”。

**步骤 3** - 我们需要激活模块。修改**config/web.php文件中的****模块**应用程序组件。

 **```
'modules' => [
   'admin' => [
      'class' => 'app\modules\admin\Module',
   ],
],

```

**步骤 4** - 要检查我们新生成的模块是否工作，请在 Web 浏览器中输入 UR **http://localhost:8080/index.php?r=admin/default/index 。**

![生成的模块有效](img/d7f045f040aaf36ef9a002ed296331bf.png)**