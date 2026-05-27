# Watir - 定位网页元素

在 Watir 中进行测试，您需要定位元素，可以通过不同的方式来完成 – 使用元素的 id、类或文本。

在本章中，我们将看到一些示例，展示了定位元素的不同方法。

## 使用元素的 ID

### 测试页

```html
<html>
   <head>
      <title>Testing UI using Watir</title>
   </head>

   <body>
      <script type = "text/javascript">
         function wsentered() {
            console.log("inside wsentered");
            var firstname = document.getElementById("firstname");

            if (firstname.value != "") {
               document.getElementById("displayfirstname").innerHTML = 
                  "The name entered is : " + firstname.value;

               document.getElementById("displayfirstname").style.display = "";
            }
         }
      </script>

      <div id = "divfirstname">
         Enter First Name : 
         <input type = "text" id = "firstname" name = "firstname" onchange = "wsentered()" />
      </div>
      <br/>
      <br/>
      <div style = "display:none;" id = "displayfirstname">
      </div>
   </body>
</html>
```

### 例子

```ruby
require 'watir'
b = Watir::Browser.new :chrome
b.goto('http://localhost/uitesting/textbox.html')
t = b.text_field(id: 'firstname') // using the id of the textbox to locate the textbox
t.exists?
t.set 'Riya Kapoor'
b.screenshot.save 'textboxbefore.png'
t.value
t.fire_event('onchange')
b.screenshot.save 'textboxafter.png'
```

在此示例中，我们使用文本框元素的 id 来定位它并设置值。

```ruby
t = b.text_field(id: 'firstname')
```

### 输出

![使用身份证](img/2471172e2e49643903a7bc9064289dd5.png)

![使用 ID 元素](img/7501d985ffddad97c55de00d0d9c6dd6.png)

如果您需要定位 `div`、`span` 或任何其他 HTML 标签，您可以使用 id 执行相同操作，如下所示 -

### 对于 `div`

```ruby
browser.div(id: "divid")
browser.div(id: /divid/)
```

### 对于 `span`

```ruby
browser.span(id: "spanid")
browser.span(id: /spanid/)
```

## 使用元素的名称

### 测试页

```html
<html>
   <head>
      <title>Testing UI using Watir</title>
   </head>

   <body>
      <script type = "text/javascript">
         function wsentered() {
            console.log("inside wsentered");
            var firstname = document.getElementById("firstname");

            if (firstname.value != "") {
               document.getElementById("displayfirstname").innerHTML = 
                  "The name entered is : " + firstname.value;

               document.getElementById("displayfirstname").style.display = "";
            }
         }
      </script>

      <div id = "divfirstname">
         Enter First Name : 
         <input type = "text" id = "firstname" name = "firstname" onchange = "wsentered()" />
      </div>
      <br/>
      <br/>
      <div style = "display:none;" id = "displayfirstname">
      </div>
   </body>
</html>
```

### 例子

```ruby
require 'watir'
b = Watir::Browser.new :chrome
b.goto('http://localhost/uitesting/textbox.html')
t = b.text_field(name: 'firstname') // name is used to locate the textbox element
t.exists?
t.set 'Riya Kapoor'
b.screenshot.save 'textboxbefore.png'
t.value
t.fire_event('onchange')
b.screenshot.save 'textboxafter.png'
```

### 输出

![使用身份证](img/2471172e2e49643903a7bc9064289dd5.png)

![使用 ID 元素](img/7501d985ffddad97c55de00d0d9c6dd6.png)

## 使用标签名称

您可以直接使用 HTML 标签来定位任何您想要的 HTML 元素，如下所示。

### 对于 `div`

```ruby
browser.div(id: "divid")
browser.div(id: /divid/)
```

### 对于 `span`

```ruby
browser.span(id: "spanid")
browser.span(id: /spanid/)
```

### 对于 `p` 标签

```ruby
browser.p(id: "ptag")
browser.p(id: /ptag/)
```

### 对于 `button`

```ruby
browser.button(id: "btnid")
browser.button(id: /btnid/)
```

## 使用类名

您可以使用元素的类名来定位该元素。可以如下所示完成 -

### 对于 `div`

```ruby
browser.div(class: "divclassname")
browser.div(class: /divclassname/)
```

### 对于 `span`

```ruby
browser.span(class: "spanclassname")
browser.span(class: /spanclassname/)
```

### 对于 `p` 标签

```ruby
browser.p(class: "pclassname")
browser.p(class: /pclassname/)
```

### 对于 `button`

```ruby
browser.button(class: "btnclassname")
browser.button(class: /btnclassname/)
```

### 对于文本框

```ruby
browser.text_field(class: 'txtclassname')
browser.text_field(class: /txtclassname/)
```

您还可以通过多个类，如下所示 -

### 对于 `div`

```ruby
browser.div(class: ["class1", "class2"])
```

## 使用文本

这是通过使用带有文本的元素来定位元素的另一种方法。例如 -

```ruby
browser.button(text: "button text")
browser.button(text: /button text/)
```

## 使用标签

您可以使用元素的标签来定位它，如下所示 -

```ruby
browser.text_field(label: "text here"))
browser.text_field(label: /text here/))
```

## 使用数据属性

如果您的 HTML 标签有数据属性，您可以使用它来定位元素，如下所示 -

例如，您可以找到如下所示的标签 -

```html
<div data-type = "test1"></div>
```

您可以按如下方式找到 `div` -

```ruby
browser.div(data-type: 'test1'))
browser.div(data-type: /test1/))
```

## 使用自定义属性

您还可以使用自定义属性来定位元素，如下所示 -

### HTML 元素示例

```html
<div itemprop = "content">
   ….
</div>
```

您可以按如下方式找到 `div` -

```ruby
browser.div(itemprop: 'content'))
browser.div(itemprop: /content/))
```

## 使用可见属性

使用 `visible` 属性的元素可以如下所示定位 -

```ruby
browser.div(visible: true)
browser.div(visible: false)
```