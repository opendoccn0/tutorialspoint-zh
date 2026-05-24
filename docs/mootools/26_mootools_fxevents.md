# MooTools - Fx.Events

* * *

Fx.Events提供了一些选项来在整个动画效果的不同级别上引发一些代码。它使您可以控制补间和变形。Fx.Events 提供的选项 -

*   **onStart** - 当 Fx 启动时，它将引发要执行的代码。

*   **onCancel** - 当 Fx 取消时，它将引发要执行的代码。

*   **onComplete** - 当 Fx 完成时，它将引发要执行的代码。

*   **onChainComplete** - 将在链式 Fx 完成时引发要执行的代码。

## 例子

让我们举个例子，网页上有div。我们继续将事件方法应用于 div。第一个方法是 onStart() 方法，当鼠标指针进入 div 区域时突出显示该 div。

第二个是 onComplete() 方法，当鼠标指针离开 div 区域时，该方法会突出显示该 div。当鼠标指针进入 div 区域时，div 大小会自动增加 400px。我们将尝试使用 Fx.Events 方法执行所有这些功能。看看下面的代码。

```
<!DOCTYPE html>
<html>

   <head>
      <style>
         #quadin {
            width: 100px;
            height: 20px;
            background-color: #F4D03F;
            border: 2px solid #808B96;
         }
         #quadout {
            width: 100px;
            height: 20px;
            background-color: #F4D03F;
            border: 2px solid #808B96;
         }
         #quadinout {
            width: 100px;
            height: 20px;
            background-color: #F4D03F;
            border: 2px solid #808B96;
         }
      </style>

      <script type = "text/javascript" src = "MooTools-Core-1.6.0.js"></script>
      <script type = "text/javascript" src = "MooTools-More-1.6.0.js"></script>

      <script type = "text/javascript">
         var enterFunction = function() {
            this.start('width', '400px');
         }
         var leaveFunction = function() {
            this.start('width', '200px');
         }

         window.addEvent('domready', function() {
            var quadIn = $('quadin');
            var quadOut = $('quadout');
            var quadInOut = $('quadinout');

            quadIn = new Fx.Tween(quadIn, {
               link: 'cancel',
               transition: Fx.Transitions.Quad.easeIn,

               onStart: function(passes_tween_element){
                  passes_tween_element.highlight('#C54641');
               },

               onComplete: function(passes_tween_element){
                  passes_tween_element.highlight('#E67F0E');
               }
            });

            quadOut = new Fx.Tween(quadOut, {
               link: 'cancel',
               transition: 'quad:out'
            });

            quadInOut = new Fx.Tween(quadInOut, {
               link: 'cancel',
               transition: 'quad:in:out'
            });

            $('quadin').addEvents({
               'mouseenter': enterFunction.bind(quadIn),
               'mouseleave': leaveFunction.bind(quadIn)
            });

            $('quadout').addEvents({
               'mouseenter': enterFunction.bind(quadOut),
               'mouseleave': leaveFunction.bind(quadOut)
            });

            $('quadinout').addEvents({
               'mouseenter': enterFunction.bind(quadInOut),
               'mouseleave': leaveFunction.bind(quadInOut)
            });
         });
      </script>
   </head>

   <body>
      <div id = "quadin"> Quad : in</div><br/>
      <div id = "quadout"> Quad : out</div><br/>
      <div id = "quadinout"> Quad : in-out</div><br/>
   </body>

</html>

```

您将收到以下输出 -

## 输出

[/mootools/src/fxevents_example.htm](/mootools/src/fxevents_example.htm)