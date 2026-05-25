# 科尔多瓦 - 存储

* * *

我们可以使用可用于在客户端应用程序上存储数据的存储 API。这将有助于用户离线时应用程序的使用，并且还可以提高性能。由于本教程是针对初学者的，因此我们将向您展示如何使用**本地存储**。在我们后续的教程之一中，我们将向您展示可以使用的其他插件。

## 第 1 步 - 添加按钮

**我们将在index.html**文件中创建四个按钮。这些按钮将位于**div class = "app"**元素内。

```
<button id = "setLocalStorage">SET LOCAL STORAGE</button>
<button id = "showLocalStorage">SHOW LOCAL STORAGE</button>
<button id = "removeProjectFromLocalStorage">REMOVE PROJECT</button>
<button id = "getLocalStorageByKey">GET BY KEY</button>

```

它将产生以下屏幕 -

![本地存储按钮](img/83aa846bee5b2031d7604fff755d94aa.png)

## 第 2 步 - 添加事件监听器

Cordova 安全策略不允许内联事件，因此我们将在 index.js 文件中添加事件侦听器。我们还将把**window.localStorage**分配给稍后将使用的**localStorage变量。**

```
document.getElementById("setLocalStorage").addEventListener("click", setLocalStorage); 
document.getElementById("showLocalStorage").addEventListener("click", showLocalStorage); 
document.getElementById("removeProjectFromLocalStorage").addEventListener 
   ("click", removeProjectFromLocalStorage); 
document.getElementById("getLocalStorageByKey").addEventListener 
   ("click", getLocalStorageByKey);  
var localStorage = window.localStorage; 	

```

## 第 3 步 - 创建函数

现在我们需要创建点击按钮时将调用的函数。第一个函数用于将数据添加到本地存储。

```
function setLocalStorage() { 
   localStorage.setItem("Name", "John"); 
   localStorage.setItem("Job", "Developer"); 
   localStorage.setItem("Project", "Cordova Project"); 
} 

```

下一个将记录我们添加到控制台的数据。

```
function showLocalStorage() { 
   console.log(localStorage.getItem("Name")); 
   console.log(localStorage.getItem("Job")); 
   console.log(localStorage.getItem("Project")); 
} 	

```

如果我们点击**“设置本地存储”**按钮，我们将把三个项目设置为本地存储。如果我们随后点击**显示本地存储**，控制台将记录我们想要的项目。

![本地存储日志](img/7b15363d17f6287e40dbb4bf347814e6.png)

现在让我们创建将从本地存储中删除项目的函数。

```
function removeProjectFromLocalStorage() {
   localStorage.removeItem("Project");
}

```

如果我们在删除项目后单击**“显示本地存储”**按钮，则输出将显示项目字段的**空值。**

![显示本地存储2](img/a76e0df2d7a5b9bd96594637e00cf360.png)

我们还可以使用**key()**方法获取本地存储元素，该方法将索引作为参数并返回具有相应索引值的元素。

```
function getLocalStorageByKey() {
   console.log(localStorage.key(0));
}

```

现在，当我们点击**GET BY KEY**按钮时，将显示以下输出。

![显示本地存储密钥](img/bec4394d68338f72a92db5c4e896a2e0.png)

### 笔记

当我们使用**key()**方法时，即使我们传递了参数**0**来检索第一个对象，控制台也会记录作业**而**不是**名称。**这是因为本地存储按字母顺序存储数据。

 **下表显示了所有可用的本地存储方法。

| 序列号 | 方法与细节 |
| 1 | **设置项目（键，值）**用于将项目设置到本地存储。 |
| 2 | **获取项目（键）**用于从本地存储获取项目。 |
| 3 | **删除项目（键）**用于从本地存储中删除项目。 |
| 4 | **键（索引）**用于通过使用本地存储中项目的**索引**来获取项目。这有助于按字母顺序对项目进行排序。 |
| 5 | **长度（）**用于检索本地存储中存在的项目数。 |
| 6 | **清除（）**用于从本地存储中删除所有键/值对。 |**