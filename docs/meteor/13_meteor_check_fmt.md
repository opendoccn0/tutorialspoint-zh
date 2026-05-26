# 流星 - 检查

`check` 方法用于查明参数或类型是否与模式匹配。

## 安装检查包

打开命令提示符窗口并安装软件包。

```shell
C:\Users\username\Desktop\meteorApp>meteor add check
```

## 使用支票

在下面的示例中，我们要检查 `myValue` 是否是字符串。既然这是真的，应用程序将继续运行，不会出现任何错误。

### 流星App.js

```javascript
var myValue = 'My Value...';
check(myValue, String);
```

在此示例中，`myValue` 不是字符串而是数字，因此控制台将记录错误。

### 流星App.js

```javascript
var myValue = 1;
check(myValue, String);
```

![流星检查日志错误](img/be4a9ee1b006ba82d39b4d0689ac5f29.png)

## 比赛测试

`Match.test` 与 `check` 类似，不同之处在于当测试失败而不是控制台错误时，我们将在不破坏服务器的情况下获得一个值。以下示例演示如何使用多个键测试对象。

### 流星App.js

```javascript
var myObject = {
   key1 : "Value 1...",
   key2 : "Value 2..."
}

var myTest = Match.test(myObject, {
   key1: String,
   key2: String
});

if ( myTest ) {
   console.log("Test is TRUE...");
} else {
   console.log("Test is FALSE...");
}
```

由于两个键都是字符串，因此测试为 `true`。控制台将记录第一个选项。

![流星匹配测试真实](img/2bf1ea34c62e2f6ced5dc672e8ab068a.png)

如果我们将 `key2` 更改为数字，测试将失败，控制台将记录第二个选项。

### 流星App.js

```javascript
var myObject = {
   key1 : "Value 1...",
   key2 : 1
}

var myValue = 1;

var myTest = Match.test(myObject, {
   key1: String,
   key2: String
});

if ( myTest ) {
   console.log("Test is TRUE...");
} else {
   console.log("Test is FALSE...");
}
```

![流星匹配测试错误](img/22875d2189a488499cdbe2ab816be891.png)