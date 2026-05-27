# VueJS - 渲染函数

我们已经看到了组件及其用法。例如，我们有一个内容需要在整个项目中重复使用。我们可以将其转换为组件并使用它。

让我们看一个简单组件的示例，看看渲染函数在其中要做什么。

## 例子

```html
<html>
   <head>
      <title>VueJs Instance</title>
      <script type = "text/javascript" src = "js/vue.js"></script>
   </head>
   <body>
      <div id = "component_test">
         <testcomponent></testcomponent>
      </div>
      <script type = "text/javascript">
         Vue.component('testcomponent',{
            template : '<h1>Hello World</h1>',
            data: function() {
            },
            methods:{
            }
         });
         var vm = new Vue({
            el: '#component_test'
         });
      </script>
   </body>
</html>
```

考虑上面的简单组件示例，该组件打印 Hello World，如以下屏幕截图所示。

![渲染函数](img/794c02b6b0f1301a2b65fd952e666c2b.png)

现在，如果我们想重用该组件，只需再次打印即可。例如，

```html
<div id = "component_test">
   <testcomponent></testcomponent>
   <testcomponent></testcomponent>
   <testcomponent></testcomponent>
   <testcomponent></testcomponent>
</div>
```

输出如下。

![组件重用](img/956bbe4ba17134d690fb7ca23cd5e6ab.png)

但是，现在我们需要对组件进行一些更改。我们不希望打印相同的文本。我们怎样才能改变它呢？如果我们在组件内输入一些内容，它会被考虑吗？

让我们考虑以下示例，看看会发生什么。

```html
<div id = "component_test">
   <testcomponent>Hello Jai</testcomponent>
   <testcomponent>Hello Roy</testcomponent>
   <testcomponent>Hello Ria</testcomponent>
   <testcomponent>Hello Ben</testcomponent>
</div>
```

输出与我们之前看到的相同。它不会按照我们想要的方式更改文本。

![组件重用](img/956bbe4ba17134d690fb7ca23cd5e6ab.png)

组件确实提供了称为`插槽`的东西。让我们利用它，看看是否能得到预期的结果。

## 例子

```html
<html>
   <head>
      <title>VueJs Instance</title>
      <script type = "text/javascript" src = "js/vue.js"></script>
   </head>
   <body>
      <div id = "component_test">
         <testcomponent>Hello Jai</testcomponent>
         <testcomponent>Hello Roy</testcomponent>
         <testcomponent>Hello Ria</testcomponent>
         <testcomponent>Hello Ben</testcomponent>
      </div>
      <script type = "text/javascript">
         Vue.component('testcomponent',{
            template : '<h1><slot></slot></h1>',
            data: function() {
            },
            methods:{
            }
         });
         var vm = new Vue({
            el: '#component_test'
         });
      </script>
   </body>
</html>
```

如上面的代码所示，在模板中我们添加了槽，因此现在它需要在组件内部发送值，如下面的屏幕截图所示。

![插槽示例](img/c5a7150f56f1f8ce93498cca123b7958.png)

现在，让我们考虑一下我们想要更改颜色和大小。例如，当前我们正在使用 `h1` 标签，我们想将同一组件的 HTML 标签更改为 `p` 标签或 `div` 标签。我们如何才能灵活地进行如此多的改变？

我们可以借助渲染函数来做到这一点。渲染函数有助于使组件动态化，并通过保持组件的通用性并帮助使用同一组件传递参数来使用所需的方式。

## 例子

```html
<html>
   <head>
      <title>VueJs Instance</title>
      <script type = "text/javascript" src = "js/vue.js"></script>
   </head>
   <body>
      <div id = "component_test">
         <testcomponent :elementtype = "'div,red,25,div1'">Hello Jai</testcomponent>
         <testcomponent :elementtype = "'h3,green,25,h3tag'">Hello Roy</testcomponent>
         <testcomponent :elementtype = "'p,blue,25,ptag'">Hello Ria</testcomponent>
         <testcomponent :elementtype = "'div,green,25,divtag'">Hello Ben</testcomponent>
      </div>
      <script type = "text/javascript">
         Vue.component('testcomponent',{
            render :function(createElement){
               var a = this.elementtype.split(",");
               return createElement(a[0],{
                  attrs:{
                     id:a[3],
                     style:"color:"+a[1]+";font-size:"+a[2]+";"
                  }
               },
               this.$slots.default
               )
            },
            props:{
               elementtype:{
                  attributes:String,
                  required:true
               }
            }
         });
         var vm = new Vue({
            el: '#component_test'
         });
      </script>
   </body>
</html>
```

在上面的代码中，我们使用以下代码更改了组件并添加了带有 `props` 属性的渲染函数。

```javascript
Vue.component('testcomponent',{
   render :function(createElement){
      var a = this.elementtype.split(",");
      return createElement(a[0],{
         attrs:{
            id:a[3],
            style:"color:"+a[1]+";font-size:"+a[2]+";"
         }
      },
      this.$slots.default
      )
   },
   props:{
      elementtype:{
         attributes:String,
         required:true
      }
   }
});
```

道具如下所示。

```javascript
props:{
   elementtype:{
      attributes:String,
      required:true
   }
}
```

我们定义了一个名为 `elementtype` 的属性，它采用字符串类型的属性字段。另一个必填字段，其中提到该字段是必填字段。

在渲染函数中，我们使用了 `elementtype` 属性，如以下代码所示。

```javascript
render :function(createElement){
   var a = this.elementtype.split(",");
   return createElement(a[0],{
      attrs:{
         id:a[3],
         style:"color:"+a[1]+";font-size:"+a[2]+";"
      }
   },
   this.$slots.default
   )
}
```

`Render` 函数将 `createElement` 作为参数并返回相同的值。`CreateElement` 创建 DOM 元素的方式与 JavaScript 中相同。我们还使用 `attrs` 字段中的值以逗号分隔元素类型。

`CreateElement` 将第一个参数作为要创建的元素标签。使用以下代码将其传递给组件。

```html
<testcomponent  :elementtype = "'div,red,25,div1'">Hello Jai</testcomponent>
```

该组件需要采用如上所示的 `props` 字段。它以 `:` 和道具的名称开头。在这里，我们传递元素标签、颜色、字体大小和元素的 `id`。

在 `render` 函数的 `createElement` 中，我们以逗号分隔，因此第一个元素是 `elementtag`，它被赋予 `createElement`，如下面的代码所示。

```javascript
return createElement(
   a[0],{
      attrs:{
         id:a[3],
         style:"color:"+a[1]+";font-size:"+a[2]+";"
      }
   },
   this.$slots.default
)
```

`a[0]` 是 html 元素标签。下一个参数是元素标签的属性。它们在以下代码段的 `attrs` 字段中定义。

```javascript
attrs:{
   id:a[3],
   style:"color:"+a[1]+";font-size:"+a[2]+";"
}
```

我们为元素标签定义了两个属性 - `id` 和 `style`。对于 `id`，我们传递 `a[3]`，这是用逗号分割后的值。使用 `style`，我们定义了 `color` 和 `font-size`。

最后是槽，这是我们在以下代码段的组件中给出的消息。

```html
<testcomponent :elementtype = "'div,red,25,div1'">Hello Jai</testcomponent>
```

我们使用以下代码定义了要在 `createElement` 中打印的文本。

```javascript
this.$slots.default
```

它采用组件字段中分配的默认值。

以下是我们在浏览器中得到的输出。

![组件字段](img/6e319c6f1dd55d57540f3419cd87d1d6.png)

元素还显示了结构。这些是我们定义的组件 -

```html
<div id = "component_test">
   <testcomponent :elementtype = "'div,red,25,div1'">Hello Jai</testcomponent>
   <testcomponent :elementtype = "'h3,green,25,h3tag'">Hello Roy</testcomponent>
   <testcomponent :elementtype = "'p,blue,25,ptag'">Hello Ria</testcomponent>
   <testcomponent :elementtype = "'div,green,25,divtag'">Hello Ben</testcomponent>
</div>
```