# 流星 - 资产

* * *

静态服务器资产位于应用程序内的**私有子文件夹中。**在下面的示例中，我们将学习如何使用简单 JSON 文件中的数据。

## 第 1 步 - 创建文件和文件夹

让我们在该文件夹中创建一个**私有**文件夹和**my-json.json**文件。**我们将在命令提示符**窗口中使用以下命令来执行此操作，但是，您也可以手动创建它。

```
C:\Users\username\Desktop\meteorApp>mkdir private

C:\Users\username\Desktop\meteorApp\private>touch my-json.json

```

## 第 2 步 - 获取文本

为了能够从文件中读取数据，我们将使用**Asssets.getText**方法。请注意，这只能从服务器端完成。由于我们使用的是 JSON，因此我们需要解析它。

```
if (Meteor.isServer) {
   var myFile = JSON.parse(Assets.getText('my-json.json'));
   console.log(myFile.data.text)
}

```

以下是命令提示符窗口中的输出。

![Meteor Asset 获取文本](img/222e4929e4f4f28afe15a5f9b393b674.png)

## 第 3 步 - 创建 EJSON 文件

**我们将在私有**文件夹中创建此文件。该文件将包含二进制数据**"myBinary": {"$binary": "c3VyZS4="}**

```
C:\Users\username\Desktop\meteorApp\private>touch my-ejson.ejson

```

## 第 4 步 - 获取二进制

要读取EJSON文件，我们可以使用**Assets.getBinary**方法。

```
if (Meteor.isServer) {
   var myFile = Assets.getBinary('my-ejson.ejson');
   console.log(EJSON.stringify(myFile));
}

```

命令提示符将记录 EJSON 值。

![Meteor 资产获得二进制](img/0e56b1299c8bbd0ff9dbe173ef18e0dd.png)