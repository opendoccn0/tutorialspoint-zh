# VueJS - 路由

VueJS 没有内置的路由器功能。我们需要遵循一些额外的步骤来安装它。

## 直接从CDN下载

最新版本的 `vue-router` 可在 [https://unpkg.com/vue-router/dist/vue-router.js](https://unpkg.com/vue-router@3.0.1/dist/vue-router.js) 获取。

`Unpkg.com` 提供基于 npm 的 CDN 链接。上述链接始终更新到最新版本。我们可以下载并托管它，并将其与脚本标签和 `vue.js` 一起使用，如下所示：

```html
<script src="/path/to/vue.js"></script>
<script src="/path/to/vue-router.js"></script>
```

## 使用 NPM

运行以下命令来安装 `vue-router`。

```bash
npm install vue-router
```

## 使用 GitHub

我们可以从 GitHub 克隆存储库，如下所示：

```bash
git clone https://github.com/vuejs/vue-router.git node_modules/vue-router
cd node_modules/vue-router
npm install
npm run build
```

让我们从一个使用 `vue-router.js` 的简单示例开始。

**例子**

```html
<html>
   <head>
      <title>VueJs Instance</title>
      <script type="text/javascript" src="js/vue.js"></script>
      <script type="text/javascript" src="js/vue-router.js"></script>
   </head>
   <body>
      <div id="app">
         <h1>Routing Example</h1>
         <p>
            <router-link to="/route1">Router Link 1</router-link>
            <router-link to="/route2">Router Link 2</router-link>
         </p>
         <!-- route outlet -->
         <!-- component matched by the route will render here -->
         <router-view></router-view>
      </div>
      <script type="text/javascript">
         const Route1 = { template: '<div style="border-radius:20px;background-color:cyan;width:200px;height:50px;margin:10px;font-size:25px;padding:10px;">This is router 1</div>' }
         const Route2 = { template: '<div style="border-radius:20px;background-color:green;width:200px;height:50px;margin:10px;font-size:25px;padding:10px;">This is router 2</div>' }
         const routes = [
            { path: '/route1', component: Route1 },
            { path: '/route2', component: Route2 }
         ];
         const router = new VueRouter({
            routes // short for `routes: routes`
         });
         var vm = new Vue({
            el: '#app',
            router
         });
      </script>
   </body>
</html>
```

**输出**

![路线 1 链接](img/6f425eda5dbbc37ac48fbb1ffc2b747d.png)

![路线 2 链接](img/54be29eabaa802b5819b595cdd63a441.png)

要开始路由，我们需要添加 `vue-router.js` 文件。从 [https://unpkg.com/vue-router/dist/vue-router.js](https://unpkg.com/vue-router@3.0.1/dist/vue-router.js) 获取代码并将其保存在文件 `vue-router.js` 中。

该脚本添加在 `vue.js` 之后，如下所示：

```html
<script type="text/javascript" src="js/vue.js"></script>
<script type="text/javascript" src="js/vue-router.js"></script>
```

在正文部分，有一个路由器链接定义如下：

```html
<p>
   <router-link to="/route1">Router Link 1</router-link>
   <router-link to="/route2">Router Link 2</router-link>
</p>
```

`<router-link>` 是一个组件，用于导航到要显示给用户的 HTML 内容。`to` 属性是目的地，即将选择要显示的内容的源文件。

在上面的代码中，我们创建了两个路由器链路。

看一下初始化路由器的脚本部分。创建了两个常量，如下所示：

```javascript
const Route1 = { template: '<div style="border-radius:20px;background-color:cyan;width:200px;height:50px;margin:10px;font-size:25px;padding:10px;">This is router 1</div>' };
const Route2 = { template: '<div style="border-radius:20px;background-color:green;width:200px;height:50px;margin:10px;font-size:25px;padding:10px;">This is router 2</div>' }
```

它们有模板，单击路由器链接时需要显示模板。

接下来是 `routes` const，它定义了要在URL 中显示的路径。

```javascript
const routes = [
   { path: '/route1', component: Route1 },
   { path: '/route2', component: Route2 }
];
```

路由定义路径和组件。当用户点击路由器链接时，路径即 `/route1` 将显示在URL中。

组件采用要显示的模板名称。路由的路径需要与到属性的路由器链接匹配。

例如， `<router-link to="path here"></router-link>`

接下来，使用以下代码为 `VueRouter` 创建实例。

```javascript
const router = new VueRouter({
   routes // short for `routes: routes`
});
```

`VueRouter` 构造函数将路由作为参数。使用以下代码将路由器对象分配给主 Vue 实例。

```javascript
var vm = new Vue({
   el: '#app',
   router
});
```

执行示例并查看浏览器中的显示。在检查和检查路由器链接时，我们会发现它向活动元素添加了类，如下面的屏幕截图所示。

![路线链接](img/af6f511a6af8e7437bcf7fb5455415fb.png)

添加的类是 `class="router-link-exact-active router-link-active"`。活动链接获取类，如上面的屏幕截图所示。另一件需要注意的事情是，`<router-link>` 被渲染为 `<a>` 标签。

## 路由器链接的道具

让我们看看要传递给 `<router-link>` 的更多属性。

### `to`

这是指定给 `<router-link>` 的目标路径。单击时，`to` 的值将在内部传递给 `router.push()`。该值必须是字符串或位置对象。当使用一个对象时，我们需要绑定它，如例2所示。

```html
<!-- 例 1 -->
<router-link to="/route1">Router Link 1</router-link>
<!-- 渲染为 -->
<a href="#/route">Router Link</a>

<!-- 例 2 -->
<router-link v-bind:to="{path:'/route1'}">Router Link 1</router-link>

<!-- 例 3: 带查询字符串的路由器链接 -->
<router-link v-bind:to="{path:'/route1', query: { name: 'Tery' }}">Router Link 1</router-link>
```

以下是例 3 的输出。

![路由示例](img/b9d90f064a3704a53b962af753462826.png)

在 URL 路径中，`name = Tery` 是查询字符串的一部分。例如：`http://localhost/vueexamples/vue_router.html#/route1?name=Tery`

### `replace`

将 `replace` 添加到路由器链接将调用 `router.replace()` 而不是 `router.push()`。使用替换时，不会存储导航历史记录。

**例子**

```html
<router-link v-bind:to="{path:'/route1', query: { name: 'Tery' }}" replace>Router Link 1</router-link>
```

### `append`

添加 `append` 到 `<router-link>` 将使路径相对。

如果我们想从路径为 `/route1` 的路由器链接转到路由器链接路径 `/route2`，则浏览器中的路径将显示为 `/route1/route2`。

**例子**

```html
<router-link v-bind:to="{ path: '/route1'}" append>Router Link 1</router-link>
```

### `tag`

目前 `<router-link>` 呈现为 `<a>` 标签。如果我们想将其呈现为其他标签，我们需要使用 `tag="tagname"` 来指定相同的标签。

**例子**

```html
<p>
   <router-link v-bind:to="{ path: '/route1'}" tag="span">Router Link 1</router-link>
   <router-link v-bind:to="{ path: '/route2'}" tag="span">Router Link 2</router-link>
</p>
```

我们已将标签指定为 `span`，这就是浏览器中显示的内容。

![标签](img/60b39697f7773651a7937bacf07fb14d.png)

现在显示的标签是一个 `span` 标签。当我们点击路由器链接进行导航时，我们仍然会看到点击。

### 活跃阶层

缺省情况下，路由器链路处于活动状态时添加的活动类为 `router-link-active`。我们可以通过设置相同的内容来覆盖该类，如以下代码所示。

```html
<style>
   ._active {
      background-color: red;
   }
</style>
<p>
   <router-link v-bind:to="{ path: '/route1'}" active-class="_active">Router Link 1</router-link>
   <router-link v-bind:to="{ path: '/route2'}" tag="span">Router Link 2</router-link>
</p>
```

使用的类是 `active-class="_active"`。这是浏览器中显示的输出。

![活跃班](img/720f4582a92e42ac92dfec03e66e8bcb.png)

### 精确活动类

应用的默认精确活动类是 `router-link-exact-active`。我们可以使用精确活动类覆盖它。

**例子**

```html
<p>
   <router-link v-bind:to="{ path: '/route1'}" exact-active-class="_active">Router Link 1</router-link>
   <router-link v-bind:to="{ path: '/route2'}" tag="span">Router Link 2</router-link>
</p>
```

这是浏览器中显示的内容。

![精确的活动类](img/279bd841b0603526752c3880e93f8d13.png)

### 事件

目前 `router-link` 默认的事件是 `click` 事件。我们可以使用事件属性来更改相同的内容。

**例子**

```html
<router-link v-bind:to="{ path: '/route1'}" event="mouseover">Router Link 1</router-link>
```

现在，当我们将鼠标悬停在路由器链接上时，它将按以下浏览器所示进行导航。将鼠标悬停在路由器链接 1 上，我们将看到导航发生变化。

![默认事件](img/e61a21476ea808f6df923bb74870321d.png)