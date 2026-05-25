# 流星 - 收藏

* * *

在本章中，我们将学习如何使用**MongoDB**集合。

## 创建收藏

我们可以使用以下代码创建一个新集合 -

### 流星App.js

```
MyCollection = new Mongo.Collection('myCollection');

```

## 添加数据

创建集合后，我们可以使用**insert**方法添加数据。

### 流星App.js

```
MyCollection = new Mongo.Collection('myCollection');

var myData = {
   key1: "value 1...",
   key2: "value 2...",
   key3: "value 3...",
   key4: "value 4...",
   key5: "value 5..."
}

MyCollection.insert(myData);

```

## 查找数据

我们可以使用**find**方法来搜索集合中的数据。

### 流星App.js

```
MyCollection = new Mongo.Collection('myCollection');

var myData = {
   key1: "value 1...",
   key2: "value 2...",
   key3: "value 3...",
   key4: "value 4...",
   key5: "value 5..."
}

MyCollection.insert(myData);

var findCollection = MyCollection.find().fetch();
console.log(findCollection);

```

控制台将显示我们之前插入的数据。

![流星收藏寻找](img/7f4432f2e1f229c8337fc71ef39f7951.png)

通过添加搜索参数，我们可以获得相同的结果。

### 流星App.js

```
MyCollection = new Mongo.Collection('myCollection');

var myData = {
   key1: "value 1...",
   key2: "value 2...",
   key3: "value 3...",
   key4: "value 4...",
   key5: "value 5..."
}

MyCollection.insert(myData);

var findCollection = MyCollection.find({key1: "value 1..."}).fetch();
console.log(findCollection);

```

## 更新数据

下一步是更新我们的数据。创建集合并插入新数据后，我们可以使用**update**方法。

### 流星App.js

```
MyCollection = new Mongo.Collection('myCollection');

var myData = {
   key1: "value 1...",
   key2: "value 2...",
   key3: "value 3...",
   key4: "value 4...",
   key5: "value 5..."
}

MyCollection.insert(myData);

var findCollection = MyCollection.find().fetch();
var myId = findCollection[0]._id;

var updatedData = {
   key1: "updated value 1...",
   key2: "updated value 2...",
   key3: "updated value 3...",
   key4: "updated value 4...",
   key5: "updated value 5..."
}

MyCollection.update(myId, updatedData);

var findUpdatedCollection = MyCollection.find().fetch();
console.log(findUpdatedCollection);

```

控制台将显示我们的集合已更新。

![流星收藏更新](img/a962f575138ea8960468675f4564c8ce.png)

## 删除数据

**可以使用remove**方法从集合中删除数据。我们在本例中设置**id**作为参数来删除特定数据。

### 流星App.js

```
MyCollection = new Mongo.Collection('myCollection');

var myData = {
   key1: "值 1...",
   key2: "值 2...",
   key3: "值 3...",
   key4: "值 4...",
   key5：“值 5...”
}

MyCollection.insert(myData);

var findCollection = MyCollection.find().fetch();
var myId = findCollection[0]._id;

MyCollection.remove(myId);

var findDeletedCollection = MyCollection.find().fetch();
console.log(findDeletedCollection);

```

控制台将显示一个空数组。

![流星收藏删除](img/07f989aa960cf5a1bc784056458f91ed.png)

如果我们想从集合中删除所有内容，我们可以使用相同的方法，但是，我们将使用空对象**{}来代替****id**。出于安全原因，我们需要在服务器上执行此操作。

 **### 流星App.js

```
if (Meteor.isServer) {

   MyCollection = new Mongo.Collection('myCollection');

   var myData = {
      key1: "值 1...",
      key2: "值 2...",
      key3: "值 3...",
      key4: "值 4...",
      key5：“值 5...”
   }

   MyCollection.insert(myData);
   MyCollection.remove({});

   var findDeletedCollection = MyCollection.find().fetch();
   console.log(findDeletedCollection);
}

```

我们还可以使用其他参数删除数据。与前面的示例一样，Meteor 将强制我们从服务器执行此操作。

### 流星App.js

```
if (Meteor.isServer) {

   MyCollection = new Mongo.Collection('myCollection');

   var myData = {
      key1: "值 1...",
      key2: "值 2...",
      key3: "值 3...",
      key4: "值 4...",
      key5：“值 5...”
   }

   MyCollection.insert(myData);
   MyCollection.remove({key1: "值 1..."});

   var findDeletedCollection = MyCollection.find().fetch();
   console.log(findDeletedCollection);
}

```

从命令窗口可以看到数据被删除了。

![流星收藏删除服务器](img/97b8b6d9567087444df6e94d33b8b9cf.png)**