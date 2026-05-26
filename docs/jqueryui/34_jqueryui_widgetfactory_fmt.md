# jQueryUI - 部件工厂

早些时候，在 jQuery 中编写自定义控件的唯一方法是扩展 `$.fn` 命名空间。这对于简单的小部件来说效果很好。假设您构建更多有状态的小部件，它很快就会变得很麻烦。为了帮助构建小部件的过程，在 jQuery UI 中引入了小部件工厂，它删除了通常与管理小部件相关的大部分样板文件。

jQueryUI Widget Factory 只是一个函数 (`$.widget`)，它接受字符串名称和对象作为参数，并创建 jQuery 插件和“类”来封装其功能。

## 句法

以下是 jQueryUI Widget Factory 方法的语法 -

```
jQuery.widget( name [, base ], prototype )
```

`name` - 它是一个字符串，包含要创建的小部件的*名称空间*和*小部件名称*（用点分隔）。

`base` - 要继承的基本小部件。这必须是一个可以使用“new”关键字实例化的构造函数。默认为 `jQuery.Widget`。

`prototype` - 用作小部件继承原型的对象。例如，jQuery UI 有一个“鼠标”插件，其余的交互插件都基于该插件。为了实现这一点，`draggable`、`droppable` 等都继承自鼠标插件，如下所示： `jQuery.widget( "ui.draggable", $.ui.mouse, {...} );` 如果您不提供此参数，则小部件将直接继承自“基本小部件” `jQuery.Widget`（请注意小写“w” `jQuery.widget` 和大写“W” `jQuery.Widget` 之间的区别）。

## 基础小部件

基础小部件是小部件工厂使用的小部件。

### 选项

下表列出了可与基本小部件一起使用的不同选项 -

| 先生。 | 选项和说明 |
| :--- | :--- |
| 1 | `disabledhide` - 如果设置为 `true`，此选项将禁用小部件。默认情况下它的值为 `false`。 **例子** `$( ".selector" ).widget({ disabled: true });` |
| 2 | `hide` - 此选项确定如何为元素的隐藏设置动画。默认情况下它的值为 `null`。 这可以是类型 - <br> - **Boolean** - 如果设置为 `false` 则不会使用动画。如果设置为 `true`，元素将以默认持续时间和默认缓动淡出。<br> - **Number** - 元素将以指定的持续时间和默认的缓动淡出。<br> - **String** - 该元素将使用指定的效果隐藏。<br> - **对象** - 如果该值是一个对象，则可以提供 `effect`、`delay`、`duration` 和 `easing` 属性。 **例子** `$( ".selector" ).widget({ hide: { effect: "explode", duration: 1000 } });` |
| 3 | `show` - 此选项确定如何对元素的显示进行动画处理。默认情况下它的值为 `null`。 这可以是类型 - <br> - **Boolean** - 如果设置为 `false`，则不会使用动画来显示元素。如果设置为 `true`，元素将以默认持续时间和默认缓动淡入。<br> - **Number** - 元素将以指定的持续时间和默认的缓动淡入。<br> - **String** - 将使用指定的效果显示元素。<br> - **对象** - 如果该值是一个对象，则可以提供 `effect`、`delay`、`duration` 和 `easing` 属性。 **例子** `$( ".selector" ).widget({ show: { effect: "explode", duration: 1000 } });` |

### 方法

下表列出了可与基本小部件一起使用的不同方法 -

| 先生。 | 动作与描述 |
| :--- | :--- |
| 1 | `_create()` - 该方法是小部件的构造函数。没有参数，但 `this.element` 和 `this.options` 已经设置。 **例子** `_create: function() { this.element.css( "background-color", this.options.color ); }` |
| 2 | `_delay( fn [, delay ] )` - 此方法在指定的延迟后调用提供的函数。返回与 `clearTimeout()` 一起使用的超时 ID。 **例子** `this._delay( this._foo, 100 );` |
| 3 | `_destroy()` - 公共 `destroy()` 方法清理所有常见数据、事件等，然后委托给此 `_destroy()` 方法进行自定义、特定于小部件的清理。 **例子** `_destroy: function() { this.element.removeClass( "my-widget" ); }` |
| 4 | `_focusable( element )` - 此方法设置元素以在焦点上应用 `ui-state-focus` 类。事件处理程序在销毁时会自动清理。 **例子** `_create: function() { this._focusable( this.element.find( ".my-items" ) ); }` |
| 5 | `_getCreateEventData()` - 所有小部件都会触发 `create` 事件。默认情况下，事件中不提供任何数据，但此方法可以返回一个对象，该对象将作为创建事件的数据传递。 **例子** `_getCreateEventData: function() { return this.options; }` |
| 6 | `_getCreateOptions()` - 此方法允许小部件定义用于在实例化期间定义选项的自定义方法。用户提供的选项会覆盖此方法返回的选项，从而覆盖默认选项。 **例子** `_getCreateOptions: function() { return { id: this.element.attr( "id" ) }; }` |
| 7 | `_hide( element, option [, callback ] )` - 此方法使用内置动画方法或使用自定义效果立即隐藏元素。请参阅 `hide` 选项以了解可能的选项值。 **例子** `this._hide( this.element, this.options.hide, function() { $( this ).remove(); });` |
| 8 | `_hoverable( element )` - 此方法设置元素在悬停时应用 `ui-state-hover` 类。事件处理程序在销毁时会自动清理。 **例子** `this._hoverable( this.element.find( "div" ) );` |
| 9 | `_init()` - 任何时候不带参数或仅使用选项哈希调用插件时，都会初始化小部件；这包括创建小部件的时间。 **例子** `_init: function() { if ( this.options.autoOpen ) { this.open(); } }` |
| 10 | `_off( element, eventName )` - 此方法解除事件处理程序与指定元素的绑定。 **例子** `this._off( this.element, "click" );` |
| 11 | `_on( [suppressDisabledCheck ] [, element ], handlers )` - 将事件处理程序绑定到指定的元素。通过事件名称中的选择器支持委派，例如 `"click .foo"`。 **例子** |

```
this._on( this.element, {
   "click a": function( event ) {
      event.preventDefault();
   }
});
```

## 方法

### `_setOption( key, value )`

此方法从 `_setOptions()` 方法中调用，用于处理每个单独的选项。小部件状态应根据更改进行更新。

**示例**

```
_setOption: function( key, value ) {
   if ( key === "width" ) {
      this.element.width( value );
   }
   if ( key === "height" ) {
      this.element.height( value );
   }
   this._super( key, value );
}
```

### `_setOptions( options )`

每当调用 `option()` 方法时都会调用此方法，无论调用 `option()` 方法的形式如何。

**示例**

```
_setOptions: function( options ) {
   var that = this,
   resize = false;
   $.each( options, function( key, value ) {
      that._setOption( key, value );
      if ( key === "height" || key === "width" ) {
         resize = true;
      }
   });
   if ( resize ) {
      this.resize();
   }
}
```

### `_show( element, option [, callback ] )`

使用内置动画方法或使用自定义效果立即显示元素。请参阅 `show` 选项以了解可能的选项值。

**示例**

```
_this._show( this.element, this.options.show, function() {
   // Focus the element when it's fully visible.
   this.focus();
}
```

### `_super( [arg ] [, ... ] )`

此方法使用任何指定的参数从父窗口小部件调用同名的方法。本质上是 `.call()`。

**示例**

```
_setOption: function( key, value ) {
   if ( key === "title" ) {
      this.element.find( "h3" ).text( value );
   }
   this._super( key, value );
}
```

### `_superApply( arguments )`

使用参数数组从父窗口小部件调用同名的方法。

**示例**

```
_setOption: function( key, value ) {
   if ( key === "title" ) {
      this.element.find( "h3" ).text( value );
   }
   this._superApply( arguments );
}
```

### `_trigger( type [, event ] [, data ] )`

此方法触发事件及其关联的回调。名称等于 `type` 的选项将作为回调被调用。

**示例**

```
this._on( this.element, {
   keydown: function( event ) {
      // Pass the original event so that the custom search event has
      // useful information, such as keyCode
      this._trigger( "search", event, {
         // Pass additional information unique to this event
         value: this.element.val()
      });
   }
});
```

### `destroy()`

此方法完全删除了小部件功能。这将使元素返回到其预初始化状态。

**示例**

```
this._on( this.element, {
   "click a": function( event ) {
      event.preventDefault();
      this.destroy();
   }
});
```

### `disable()`

此方法禁用该小部件。

**示例**

```
this._on( this.element, {
   "click a": function( event ) {
      event.preventDefault();
      this.disable();
   }
});
```

### `enable()`

此方法启用小部件。

**示例**

```
this._on( this.element, {
   "click a": function( event ) {
      event.preventDefault();
      this.enable();
   }
});
```

### `option( optionName )`

此方法获取当前与指定 `optionName` 关联的值。

**示例**

```
this.option( "width" );
```

### `option()`

此方法获取一个对象，其中包含表示当前小部件选项哈希的键/值对。

**示例**

```
var options = this.option();
for ( var key in options ) {
   console.log( key, options[ key ] );
}
```

### `option( optionName, value )`

此方法设置与指定 `optionName` 关联的小部件选项的值。

**示例**

```
this.option( "width", 500 );
```

### `option( options )`

此方法为小部件设置一个或多个选项。

**示例**

```
this.option({
   width: 500,
   height: 500
});
```

### `widget()`

此方法返回一个包含原始元素或其他相关生成元素的 jQuery 对象。

**示例**

```
_create: function() {
   this.widget().css( "border", "2px solid red" );
}
```

## 事件

### `create( event, ui )`

创建小部件时会触发此事件。其中 `event` 是 `Event` 类型，`ui` 是 `Object` 类型。

**语法**

```
$( ".selector" ).widget({
   create: function( event, ui ) {}
});
```

## jQueryUI 小部件工厂生命周期

jQueryUI 小部件工厂提供了一种面向对象的方法来管理小部件的生命周期。这些生命周期活动包括 -

创建和销毁小部件：例如，

```
$( "#elem" ).progressbar();
```

更改小部件选项：例如

```
$( "#elem" ).progressbar({ value: 20 });
```

在子类小部件中进行“超级”调用：例如

```
$( "#elem" ).progressbar( "value" );
or 
$( "#elem" ).progressbar( "value", 40 );
```

事件通知：例如

```
$( "#elem" ).bind( "progressbarchange", function() {
   alert( "The value has changed!" );
});
```

## 例子

现在让我们在以下示例中创建一个自定义小部件。我们将创建一个按钮小部件。我们将在以下示例中了解如何在小部件中创建选项、方法和事件 -

### 创建自定义小部件

让我们首先创建一个简单的自定义小部件。

```
<!DOCTYPE html>
<html>
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Widget - Default functionality</title>
      <link rel = "stylesheet" href = "//code.jquery.com/ui/1.10.4/themes/smoothness/jquery-ui.css">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <script>
         $(function() {
            $.widget("iP.myButton", {
               _create: function() { 
                  this._button = $("<button>"); 
                  this._button.text("My first Widget Button");
                  this._button.width(this.options.width) 
                  this._button.css("background-color", this.options.color);    
                  this._button.css("position", "absolute");   
                  this._button.css("left", "100px");            
                  $(this.element).append(this._button);
               },
            });
            $("#button1").myButton();
         });
      </script>
   </head>

   <body>
      <div id = "button1"></div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `widgetfactoryexample.htm` 中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出 -

[/jqueryui/src/custom_widget.htm](/jqueryui/src/custom_widget.htm)

### 向自定义小部件添加选项

在前面的示例中，我们使用`_create`函数创建自定义控件。但用户通常希望通过设置和修改选项来自定义控件。我们可以定义一个选项对象，它存储您定义的所有选项的默认值。`_setOption`函数就是用于此目的。用户设置的每个单独选项都会调用它。这里我们设置按钮的`宽度`和`背景颜色`。

```html
<!DOCTYPE html>
<html>
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Widget - Default functionality</title>
      <link rel = "stylesheet" href = "//code.jquery.com/ui/1.10.4/themes/smoothness/jquery-ui.css">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <script>
         $(function() {
            $.widget("iP.myButton", {
               _create: function() { 
                  this._button = $("<button>"); 
                  this._button.text("My first Widget Button");
                  this._button.width(this.options.width) 
                  this._button.css("background-color", this.options.color);    
                  this._button.css("position", "absolute");   
                  this._button.css("left", "100px");            
                  $(this.element).append(this._button);
               },
               _setOption: function(key, value) { 
                  switch (key) { 
                     case "width": 
                     this._button.width(value); 
                     break; 
                     case "color":
                     this._button.css("background-color",value);
                     break; 
                  } 
               },
            });
            $("#button2").myButton();
            $("#button2").myButton("option", {width:100,color:"#cedc98"});
         });
      </script>
   </head>

   <body>
      <div id = "button2"></div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`widgetfactoryexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出 -

`/jqueryui/src/widgetfactory_example.htm`

### 向自定义小部件添加方法

在下面的示例中，我们将添加用户可以使用的方法，这些方法很容易构建到框架中。我们将编写一个 Move 方法，将按钮移动指定的水平距离。为了做到这一点，我们还需要在`_create`函数中设置`position`和`left`属性-

```javascript
this._button.css("position", "absolute");   
this._button.css("left", "100px");  
```

接下来，用户现在可以以通常的 jQuery UI 方式调用您的方法 -

```javascript
$("button3").myButton("move", 200);
```

```html
<!DOCTYPE html>
<html>
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Widget - Default functionality</title>
      <link rel = "stylesheet" href = "//code.jquery.com/ui/1.10.4/themes/smoothness/jquery-ui.css">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <script>
         $(function() {
            $.widget("iP.myButton", {
               _create: function() { 
                  this._button = $("<button>"); 
                  this._button.text("My first Widget Button");
                  this._button.width(this.options.width) 
                  this._button.css("background-color", this.options.color);    
                  this._button.css("position", "absolute");   
                  this._button.css("left", "100px");            
                  $(this.element).append(this._button);
               },

               move: function(dx) { 
                  var x = dx + parseInt(this._button.css("left")); 
                  this._button.css("left", x); 
                  if(x>400) { this._trigger("outbounds",{},  {position:x}); }
               }
            });
            $("#button3").myButton();
            $("#button3").myButton("move", 200);
         });
      </script>
   </head>

   <body>
      <div id = "button3"></div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`widgetfactoryexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出 -

`/jqueryui/src/widgetfactory_custom_widget.htm`

### 将事件添加到自定义小部件

在此示例中，我们将演示如何创建事件。要创建事件，您所要做的就是使用 `_trigger` 方法。第一个参数是事件的名称，第二个参数是您要传递的任何标准事件对象，第三个参数是您要传递的任何自定义事件对象。

在这里，当按钮移动超过 x=400 时，我们将触发一个事件。您所要做的就是添加到移动功能 -

```javascript
if(x<400) { this._trigger("outbounds",{}, {position:x}); }
```

在这种情况下，事件称为出站，并且空事件对象与自定义事件对象一起传递，该对象仅提供位置作为其唯一属性。

整个移动函数是 -

```javascript
move: function(dx) {
   var x = dx + parseInt(this._button.css("left")); 
   this._button.css("left", x); 
   if(x<400) { this._trigger("outbounds",{}, {position:x}); }
}
```

用户只需定义一个同名选项即可设置事件处理函数。

```javascript
$("button4").myButton("option", {
   width: 100, 
   color: "red",
   outbounds:function(e,ui) {
      alert(ui.position);}
});
```

```html
<!DOCTYPE html>
<html>
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Widget - Default functionality</title>
      <link rel = "stylesheet" href = "//code.jquery.com/ui/1.10.4/themes/smoothness/jquery-ui.css">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <script>
         $(function() {
            $.widget("iP.myButton", {
               _create: function() { 
                  this._button = $("<button>"); 
                  this._button.text("My first Widget Button");
                  this._button.width(this.options.width) 
                  this._button.css("background-color", this.options.color);    
                  this._button.css("position", "absolute");   
                  this._button.css("left", "100px");            
                  $(this.element).append(this._button);
               },
               move: function(dx) { 
                  var x = dx + parseInt(this._button.css("left")); 
                  this._button.css("left", x); 
                  if(x>400) { this._trigger("outbounds",{},  {position:x}); }
               }
            });
            $("#button4").myButton();
            $("#button4").on("mybuttonoutbounds", function(e, ui) {
               alert("out");
            });
            $("#button4").myButton("move", 500);
         });
      </script>
   </head>

   <body>
      <div id = "button4"></div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`widgetfactoryexample.htm`中，并在支持 JavaScript 的标准浏览器中打开它，将打开一个警告框。

`/jqueryui/src/widgetfactory_adding_options.htm`