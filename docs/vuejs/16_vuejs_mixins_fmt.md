# VueJS - 混合

Mixin 基本上是与组件一起使用的。它们在组件之间共享可重用的代码。当组件使用mixin时，mixin的所有选项都会成为组件选项的一部分。

## 例子

```html
<html>
   <head>
      <title>VueJs Instance</title>
      <script type = "text/javascript" src = "`js/vue.js`"></script>
   </head>
   <body>
      <div id = "databinding"></div>
      <script type = "text/javascript">
         var vm = new Vue({
            el: '#databinding',
            data: {
            },
            methods : {
            },
         });
         var myMixin = {
            created: function () {
               this.startmixin()
            },
            methods: {
               startmixin: function () {
                  alert("Welcome  to mixin example");
               }
            }
         };
         var Component = Vue.extend({
            mixins: [myMixin]
         })
         var component = new Component();
      </script>
   </body>
</html>
```

## 输出

![混入](img/2a5ab6a08fe0bf4549f8312c34a61d93.png)

当 mixin 和组件包含重叠选项时，它们会合并，如下例所示。

```html
<html>
   <head>
      <title>VueJs Instance</title>
      <script type = "text/javascript" src = "`js/vue.js`"></script>
   </head>
   <body>
      <div id = "databinding"></div>
      <script type = "text/javascript">
         var mixin = {
            created: function () {
               console.log('mixin called')
            }
         }
         new Vue({
            mixins: [mixin],
            created: function () {
               console.log('component called')
            }
         });
      </script>
   </body>
</html>
```

现在 mixin 和 vue 实例创建了相同的方法。这是我们在控制台中看到的输出。如图所示，vue 和 mixin 的选项将被合并。

![混合重叠](img/87d904ce42f71873acd0358784286863.png)

如果方法中碰巧有相同的函数名，那么主 vue 实例将优先。

## 例子

![](img/ecbd3f9d636dc55b3baec61a4c7223cd.png)

```html
<html>
   <head>
      <title>VueJs Instance</title>
      <script type = "text/javascript" src = "`js/vue.js`"></script>
   </head>
   <body>
      <div id = "databinding"></div>
      <script type = "text/javascript">
         var mixin = {
            methods: {
               hellworld: function () {
                  console.log('In HelloWorld');
               },
               samemethod: function () {
                  console.log('Mixin:Same Method');
               }
            }
         };
         var vm = new Vue({
            mixins: [mixin],
            methods: {
               start: function () {
                  console.log('start method');
               },
               samemethod: function () {
                  console.log('Main: same method');
               }
            }
         });
         vm.hellworld();
         vm.start();
         vm.samemethod();
      </script>
   </body>
</html>
```

我们将看到 mixin 有一个 `method` 属性，其中定义了 `helloworld` 和 `Samemethod` 函数。类似地，vue 实例有一个 `methods` 属性，其中又定义了两个方法 `start` 和 `samemethod`。

调用以下每个方法。

```javascript
vm.hellworld(); // In HelloWorld
vm.start(); // start method
vm.samemethod(); // Main: same method
```

如上所示，我们调用了 `helloworld`、`start` 和 `Samemethod` 函数。mixin 中也存在 `Samemethod`，但是，优先级将给予主实例，如以下控制台所示。

![Mixin 作为方法](img/36bc92296e466b53cb5ab28bd55e68d8.png)