# Polymer - Quick Guide

## Polymer - Overview
## Polymer - Installation
## Polymer - Elements
## Polymer - Custom Elements
## Polymer - Shadow DOM and Styling
## Polymer - Events
## Polymer - Data System

Polymer.js is a JavaScript library created by Google that allows reusing the HTML elements for building applications with components.

Polymer is an open-source JavaScript library developed by Google developers and was initially released on May 27, 2015. The stable release is 1.7.0 and it was released on September 29, 2016.

## Why Use Polymer.js?

*   It allows to create our own custom elements easily using the HTML, CSS, and JavaScript for adding interactions to the element.
*   It is created by Google that provides cross-browser compatible applications along with the web components.
*   It provides both one-way and two-way data binding.
*   It provides Polymer command line interface for managing the projects from simple components to complicated web applications.

## Features of Polymer.js

*   It is a JavaScript library built on top of the web standards APIs that allow building custom HTML elements.
*   It provides the polyfills (web component specifications) for creating our own customized and reusable elements.
*   It uses the web component standards for the creation of reusable widgets in web documents and web applications.
*   It uses Google material design for the development of hybrid mobile application.
*   It distributes the custom elements across the network and the users can use these elements with the help of HTML Imports.

It's easy to configure Polymer in your system. Following are the two ways to install Polymer.

*   The Polymer CLI (Command Line Interface)
*   The Bower

## Installing Polymer Using Polymer CLI

**Step 1** − Install Polymer using the following `npm` command.

```
npm install -g polymer-cli@next
```

**Step 2** − Check the successful installation and version using the following command.

```
polymer --version
```

If it has installed successfully, then it will show the version as −

**Step 3** − Create a directory with the name of your choice and switch to that directory.

```
mkdir polymer-js
cd polymer-js
```

**Step 4** − To initialize your project, run the following command in your `polymer-js` directory.

```
polymer init
```

After executing the above command, it will show something like this −

```
C:\polymer-js>polymer init
? Which starter template would you like to use?
   1) polymer-1-element - A simple Polymer 1.0 element template
   2) polymer-2-element - A simple Polymer 2.0 element template
   3) polymer-1-application - A simple Polymer 1.0 application template
   4) polymer-2-application - A simple Polymer 2.0 application
   5) polymer-1-starter-kit - A Polymer 1.x starter application template, with
      navigation and "PRPL pattern" loading
   6) polymer-2-starter-kit - A Polymer 2.x starter application template, with
      navigation and "PRPL pattern" loading
   7) shop - The "Shop" Progressive Web App demo
   Answer: 4
```

**Step 5** − Select the `polymer-2-application` from the above given options.

Now, start your project using the following command.

```
polymer serve
```

## Installing Polymer Using Bower

**Step 1** − To start from scratch using Bower method, install the Bower using the following command.

```
npm install -g bower
```

**Step 2** − Install the Polymer using the following command.

```
npm install -g polymer-cli@next
```

**Step 3** − Check the successful installation and version of Polymer, using the following command.

```
polymer --version
```

If it has installed successfully, then it will show the version as −

```
0.18.0-pre.13.
```

**Step 4** − To install the latest Polymer 2.0 RC release from bower, use the following command.

```
bower install Polymer/polymer#^2.0.0-rc.3
```

**Step 5** − Create a `index.html` file and add the following code in the `<head>` tag.

```
<script src = "/bower_components/webcomponentsjs/webcomponentsloader.js"></script>
// it loads the polyfills

<link rel = "import" href = "/bower_components/polymer/polymer.html">
// it import Polymer
```

**Step 6** − Start your project using the following command.

```
polymer serve
```

## Building for Deployment

To build your project for deployment, `polymer build` command is an easier way, which will minify, compile, or bundle your code depending on the command line flags.

To create a universal build that works on all browsers, use the following command.

```
polymer build --js-compile
```

The above command will build the project to `build/default` and you can start this directory, using the following command.

```
polymer serve build/default
```

Polymer 2.0 uses ES6 and HTML Custom Elements. For best practice, it is always good to use ES6 to browsers with full ES6 support and compile ES5 to old browsers that don't support ES6. The following table shows the best strategy for your project.

| Strategy | Easiest for cross-browser support | Most optimal for WC v1 performance |
| --- | --- | --- |
| Server | Any server works, including static ones | Differential serving required |
| Deployed Code | ES5 transpiled | ES6 |
| Polyfill Loader | `webcomponents-es5-loader.js` | `webcomponents-loader.js` |

Polymer elements are a set of visual and non-visual elements designed to work with the layout, user interaction, selection, and scaffolding applications. These include everything from a simple button to a dialog box with neat visual effects. The following table shows different types of polymer elements.

| Sr.No. | Types & Description |
| --- | --- |
| 1 | [app elements](/polymer/polymer_app-elements.htm) The app elements are useful when building entire applications. |
| 2 | [iron elements](/polymer/polymer_iron-elements.htm) These are the basic building blocks for creating an application. |
| 3 | [paper elements](/polymer/polymer_paper-elements.htm) The paper elements are a set of UI components designed to implement Google's material design guidelines. |
| 4 | [google Web components](/polymer/polymer_google-Web-components.htm) The google Web component are a stock of web components for Google APIs & services. |
| 5 | [gold elements](/polymer/polymer_gold-elements.htm) The gold elements are built for e-commerce-specific use cases. |
| 6 | [neon elements](/polymer/polymer_neon-elements.htm) It is used for implementing animated transitions for Polymer elements using web animations. |
| 7 | [platinum elements](/polymer/polymer_platinum-elements.htm) The platinum elements provide features to turn your web page into a true webapp. |
| 8 | [molecules elements](/polymer/polymer_molecules_elements.htm) The molecule element helps to develop an application easily and is used to connect a group of plugins to the Polymer application. |

Polymer is a framework that allows creating custom elements using standard HTML elements. Custom web elements provide the following features −

*   It provides custom element name with associating class.
*   When you change the state of custom element instance, it will request the lifecycle callbacks.
*   If you change the attributes on an instance, then callback will be requested.

You can define the custom element using ES6 class and class can be associated with the custom element as shown in the following code.

```
//ElementDemo class is extending the HTMLElement
class ElementDemo extends HTMLElement {
   // code here
};

//link the new class with an element name
window.customElements.define('element-demo', ElementDemo);
```

The custom element can be used as a standard element as shown below −

```
<element-demo></element-demo>
```

**Note** − Custom element name should start with a lower case letter and contain a dash between the names.

## Custom Element Lifecycle

Custom element lifecycle provides a set of custom element reactions which are responsible for change in element lifecycle and are defined in the following table.

| Sr.No. | Reactions & Description |
| :--- | :--- |
| 1 | `constructor` - When you create an element or define the previously-created element, this element reaction will be called. |
| 2 | `connectedCallback` - When you add an element to a document, this element reaction will be called. |
| 3 | `disconnectedCallback` - When you remove an element from a document, this element reaction will be called. |
| 4 | `attributeChangedCallback` - Whenever you change, append, remove, or replace an element from a document, this element reaction will be called. |

## Element Upgrades

We can use custom elements before defining them by specification and any existing instances of an element will be upgraded to the custom class by adding a definition to that element.

The custom element state contains the following values:

*   `uncustomized` - The valid custom element name is either a built-in element or an unknown element, which cannot become a custom element.
*   `undefined` - The element can have a valid custom element name, but it cannot be defined.
*   `custom` - The element can have a valid custom element name, which can be defined and upgraded.
*   `failed` - Trying to upgrade the failed element of an invalid class.

## Defining an Element

A custom element can be defined by creating a class which extends `Polymer.Element` and it passes the class to `customElements.define` method. The class contains `is` getter method that returns a HTML tag name of the custom element. For instance:

```javascript
//ElementDemo class is extending the Polymer.Element 
class ElementDemo extends Polymer.Element {
   static get is() { return 'element-demo'; }
   static get properties() {
      . . .
      . . .
   }
   constructor(){
      super();
      . . .
      . . .
   }
   . . .
   . . .
}

//Associate the new class with an element name
window.customElements.define(ElementDemo.is, ElementDemo);

// create an instance with createElement
var el1 = document.createElement('element-demo');
```

### Imports and APIs

The Polymer elements can be defined by specifying the following three HTML imports:

*   `polymer-element.html` - It specifies the `Polymer.Element` base class.
*   `legacy-element.html` - It extends `Polymer.Element` using `Polymer.LegacyElement` base class and adds 1.x compatible legacy API. It also creates hybrid elements by defining the legacy `Polymer()` factory method.
*   `polymer.html` - It comprises the Polymer base classes along with helper elements, which were included in the 1.x polymer.html.

### Define an Element in the Main HTML Document

You can define an element in the main HTML document using `HTMLImports.whenReady()` function.

### Example

The following example shows how to define an element in the main HTML document. Create an `index.html` file and add the following code.

```html
<!doctype html>
<html lang = "en">
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>
      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "define-element.html">
   </head>

   <body>
      <define-element></define-element>
   </body>
</html>
```

Now create a custom element called `define-element.html` and include the following code.

```html
<dom-module id = "define-element">
   <template>
      <h2>Welcome to Tutorialspoint!!!</h2>
   </template>

   <script>
      HTMLImports.whenReady(function(){
         Polymer ({
            is: "define-element"
         })
      })  
   </script>
</dom-module>
```

### Output

To run the application, navigate to the created project directory and run the following command.

```bash
polymer serve
```

Now open the browser and navigate to `http://127.0.0.1:8081/`. Following will be the output.

![Polymer Define Element](img/527c2576ce066297aa2d15a4a17dd677.png)

### Define a Legacy Element

Legacy element can be used to register an element using the `Polymer` function, which takes the prototype for a new element. The prototype should contain `is` which defines the HTML tag name for a custom element.

### Example

```javascript
//registering an element
ElementDemo = Polymer ({
   is: 'element-demo',

   //it is a legecy callback, called when the element has been created
   created: function() {
     this.textContent = 'Hello World!!!';
   }
});

//'createElement' is used to create an instance
var myelement1 = document.createElement('element-demo');

//use the constructor create an instance
var myelement2 = new ElementDemo();
```

## Lifecycle Callbacks

Lifecycle callbacks are used to accomplish the tasks for built-in features of `Polymer.Element` class. Polymer uses `ready` callback, which will be invoked when Polymer completes creating and initializing DOM elements.

Following is a list of legacy callbacks in Polymer.js.

*   `created` - It is called when you create an element before setting the property values and initializing local DOM.
*   `ready` - It is called when you create an element after setting the property values and initializing local DOM.
*   `attached` - It is called after attaching the element to the document and can be called more than one time throughout the lifetime of an element.
*   `detached` - It is called after detaching the element from the document and can be called more than once throughout the lifetime of an element.
*   `attributeChanged` - It is called when there are changes in an element's attributes and it holds the attribute changes, which are not compatible with the declared properties.

## Declaring Properties

The properties can be declared on an element to add default value and other specific features in the data system and they can be used to specify the following features:

*   It specifies the property type and default value.
*   It calls the observer method, when there are changes in the property value.
*   It specifies the read-only status to stop the unexpected changes to the property value.
*   It provides support for two-way data binding, which triggers an event when you change the property values.
*   It is a computed property, which calculates a value dynamically depending on the other properties.
*   It updates and reflects the corresponding attribute value, when you change the property values.

The following table shows keys for each property, which are supported by the `properties` object.

| Sr.No. | Key & Description | Type |
| :--- | :--- | :--- |
| 1 | `type` - It deserializes from an attribute whose property type is determined using the type's constructor. | constructor (`Boolean`, `Date`, `Number`, `String`, `Array` or `Object`) |
| 2 | `value` - It specifies the default value for the property and if it is a function, then it uses the return value as the default value of the property. | `boolean`, `number`, `string` or `function`. |
| 3 | `reflectToAttribute` - If this key sets to `true`, then it sets the corresponding attribute on the host node. The attribute can be created as a standard HTML boolean attribute, if you set the property value as `Boolean`. | `boolean` |
| 4 | `readOnly` - You cannot set the property directly by assignment or data binding, if this key is set to `true`. | `boolean` |
| 5 | `notify` - You can use the property for two-way data binding, if this key is set to `true` and when you change the property, `property-name-changed` event will get triggered. | `boolean` |
| 6 | `computed` - You can calculate the value of an argument whenever it changes, by invoking the method and value will be simplified as method name and argument list. | `string` |
| 7 | `observer` - Invoke the method name, which is simplified by a value, when the property value changes. | `string` |

## Attribute Deserialization

根据指定的类型以及元素实例上相同的属性名，反序列化与实例上属性匹配的属性名，前提是该属性在`properties`对象中进行了配置。

如果`properties`对象中没有定义其他属性选项，您可以直接将指定类型设置为该属性的值；否则，它将为`properties`配置对象中的`type`键提供值。

## Configuring Boolean Properties

布尔属性可以通过标记进行配置，将其设置为`false`；如果设置为`true`，则无法从标记配置，因为无论属性是否有值，都会被等同于`true`。因此，这是Web平台属性的标准行为。

对象和数组属性可以通过以JSON格式传递值来配置，如下所示：

```html
<element-demo player = '{ "name": "Sachin", "country": "India" }'></element-demo>
```

## Configuring Default Property Values

默认属性可以使用`properties`对象中的`value`字段进行配置，该值可以是原始值，也可以是返回值的函数。

### Example

以下示例描述了如何在`properties`对象中配置默认属性值。

```html
<link rel = "import" href = "../../bower_components/polymer/polymer-element.html">

<!--it specifies the start of an element's local DOM-->
<dom-module id="polymer-app">
   <template>
      <style>
         :host {
            color:#33ACC9;
         }
      </style>
      <h2>Hello...[[myval]]!</h2>	
   </template>

   <script>
      //custom element extending the Polymer.Element class
      class PolymerApp extends Polymer.Element {
         static get is() { return 'polymer-app'; }
         static get properties() {
            return {
               myval: {
                  type: String,
                  //displaying this value on screen
                  value: 'Welcome to Tutorialspoint;!!!'
               },
               data: {
                  type: Object,
                  notify: true,
                  value: function() { return {}; }
               }
            }
         }
      }
      window.customElements.define(PolymerApp.is, PolymerApp);
   </script>
</dom-module>
```

### Output

如前面的示例所示运行应用程序，并导航到`http://127.0.0.1:8000/`。输出将如下所示。

![Polymer Configure Default Property Value](img/10f6dcd778e56d61a038df05189fe51d.png)

## Read-only Properties

通过在`properties`对象中将`readOnly`标志设置为`true`，可以避免对生成的数据进行意外更改。元素使用约定`_setProperty(value)`的设置器来更改属性值。

### Example

以下示例描述了在`properties`对象中使用只读属性。创建一个`index.html`文件并添加以下代码。

```html
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>

      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "my-element.html">
   </head>

   <body>
      <my-element></my-element>
   </body>
</html>
```

现在，创建另一个名为`my-element.html`的文件并包含以下代码。

```html
<link rel = "import" href = "bower_components/polymer/polymer-element.html">
<link rel = "import" href = "prop-element.html">

<!--it specifies the start of an element's local DOM-->
<dom-module id = "my-element">
   <template>
      <prop-element my-prop = "{{demoProp}}"></prop-element>
      <p>Present value: <span>{{demoProp}}</span></p>
   </template>

   <script>
      Polymer ({
         is: "my-element", properties: {
            demoProp: String
         }
      });
   </script>
</dom-module>
```

接下来，再创建一个名为`prop-element.html`的文件并添加以下代码。

```html
<!--it specifies the start of an element's local DOM-->
<dom-module id="prop-element">
   <template>
      <button on-click="onClickFunc">Change value</button>
   </template>

   <script>
      Polymer ({
         is: "prop-element", properties: {
            myProp: {
               type: String,
               notify: true,
               readOnly: true,
               value: 'This is initial value...'
            }
         },
         onClickFunc: function(){
            this._setMyProp('This is new value after clicking the button...');
         }
      });
   </script>
</dom-module>
```

### Output

如前面的示例所示运行应用程序，并导航到`http://127.0.0.1:8081/`。输出将如下所示。

![Polymer Read Only Properties](img/a46e69be50fdc02b7ab8cb9ef6fe5e87.png)

点击按钮后，它将更改值，如以下屏幕截图所示。

![Polymer Read Only Properties](img/1ec0e73df49ffb5d213c915a92baa353.png)

## Reflecting Properties to Attributes

通过在`properties`配置对象中的属性上将`reflectToAttribute`设置为`true`，可以将HTML属性与属性值同步。

## Attribute Serialization

在将属性反映或绑定到属性时，属性值可以被序列化为属性，默认情况下，序列化方式取决于值的当前类型。

*   `String` - 无需序列化。
*   `Date` 或 `Number` - 使用`toString`序列化值。
*   `Boolean` - 将显示的无值属性设置为`true`或`false`。
*   `Array` 或 `Object` - 使用`JSON.stringify`序列化值。

Shadow DOM是DOM的一个新属性，用于构建组件。

**Example**

在以下代码中，头部组件包含页面标题和菜单按钮。

```html
<header-demo>
   <header>
      <h1>
         <button>
```

Shadow DOM允许将子元素定位在作用域子树中，这被称为`shadow tree`。

```html
<header-demo>
   #shadow-root
   <header>
      <h1>
      <button>
```

`shadow-root`根被称为影子树的顶部，附加到树的元素被称为影子宿主（`header-demo`）。这个影子宿主包含一个名为`shadowRoot`的属性，该属性指定了影子根。影子根使用`host`属性来标识宿主元素。

# Shadow DOM and Composition

The shadow tree can be rendered instead of element's children, if there is an element in the shadow DOM. The element's children can be rendered by adding the `<slot>` element to the shadow tree.

For instance, use the following shadow tree for `<header-demo>`.

```
<header>
   <h1><slot></slot></h1>
   <button>Menu</button>
</header>
```

Add the children to `<my-header>` element as −

```
<header-demo>Shadow DOM</header-demo>
```

The header replaces the `</slot>` element with the above specified children as −

```
<header-demo>
   <header>
      <h1>Shadow DOM</h1>
      <button>Menu</button>
   </header>
</header-demo>
```

### Fallback Content

The fallback content can be displayed when there are no nodes allocated to the slot. For instance −

```
<my-element>
   #shadow-root
   <slot id = "myimgicon">
      <img src = "img-demo.png">
   </slot>
   <slot></slot>
<my-element>
```

You can provide your own icon for an element as −

```
<my-element>
   <img slot = "myimgicon" src = "warning.png">
<my-element>
```

### Multi-level Distribution

You can allocate the slot element to a slot, which is known as multi-level distribution.

For instance, take two levels of a shadow tree as shown below −

```
<parent-element>
   #shadow-root
      <child-element>
      <!-- display the light DOM children of parent-element inside child-element -->
      <slot id = "parent-slot">

   <child-element>
      #shadow-root
         <div>
            <!-- Render the light DOM children inside div by using child-element -->
            <slot id = "child-slot">
```

Consider the following code −

```
<parent-element>
   <p>This is light DOM</p>
<parent-element>
```

The structure of a flattened tree looks like the following.

```
<parent-element>
   <child-element>
      <div>
         <slot id = "child-slot">
            <slot id = "parent-slot">
               <p>This is light DOM</p>
```

Shadow DOM uses the following Slot APIs for checking distribution −

*   `HTMLElement.assignedSlot` − It allocates the slot for an element and returns null, if there is no allocation of an element to a slot.
*   `HTMLSlotElement.assignedNodes` − It provides the list of nodes along with the slot and returns the distributed nodes, when you set the flatten option to true.
*   `HTMLSlotElement.slotchange` − This event triggers when there are changes in the slot's distributed nodes.

# Event Retargeting

It specifies the event's target in which the element can be represented in the same scope as the listening element. It provides an event from a custom element, which looks like it's coming from the custom element tag, as opposed to an element within.

### Example

The following example shows the use of event retargeting in the Polymer.js. Create a file called `index.html` and put the following code in it.

```
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>
      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "retarget-event.html">
   </head>

   <body>
      <template id = "myapp" is = "dom-bind">
         <retarget-event on-tap = "clicky"></retarget-event>
      </template>

      <script>
         var myval = document.querySelector('#myapp');
         myval.clicky = function(e) {
            console.log("The retargeted result:", Polymer.dom(myval));
            console.log("Normal result:", e);
         };
      </script>
   </body>
</html>
```

Now, create another file called `retarget-event.html` and include the following code.

```
<link rel = "import" href = "bower_components/polymer/polymer-element.html">

//it specifies the start of an element's local DOM
<dom-module id = "retarget-event">

   <template>
      <span>Click on this text to see result in console...</span>
   </template>

   <script>
      Polymer ({
         is: 'retarget-event',
      });
   </script>
</dom-module>
```

### Output

To run the application, navigate to the created project directory and run the following command.

```
polymer serve
```

Now open the browser and navigate to `http://127.0.0.1:8081/`. Following will be the output.

![Polymer Retarget Events](img/5fb3c13f1b09318cca18275b98ea4aa2.png)

Click the above text and open the console to see a retargeted event as shown in the following screenshot.

![Polymer Retarget Events](img/bf8a617e3e933374ac4622328511be4a.png)

# Shadow DOM Styling

You can style the shadow DOM using the style properties, which inherit from the host to the shadow tree.

### Example

```
<style>
   .mydemo { background-color: grey; }
</style>

<my-element>
#shadow-root
   <style>
      //this div will have blue background color
      div { background-color: orange; }
   </style>
   <div class = "mydemo">Demo</div>
```

# DOM Templating

The DOM subtree can be created for an element using the DOM templating. You can create the shadow root for the element and copy the template into a shadow tree by adding DOM template to an element.

The DOM template can be specified in two ways −

*   Create a `<dom-module>` element, which should match an element's name along with an `id` attribute.
*   Define a `<template>` element inside the `<dom-module>`.

### Example

```
<dom-module id = "my-template">
   <template>I am in my template!!!</template>

   <script>
      class MyTemplate extends Polymer.Element {
         static get is() { return  'my-template' }
      }
      customElements.define(MyTemplate.is, MyTemplate);
   </script>
</dom-module>
```

# Style an Element's Shadow DOM

Shadow DOM allows to style the custom elements using styling properties such as fonts, text colors, and classes, without applying it outside the scope of your element.

Let's style the host element using the `:host` selector (an element attached to the shadow DOM is called as the host). Create a file called `polymer-app.html` and add the following code in it.

```
<link rel = "import" href = "../../bower_components/polymer/polymer-element.html">

<dom-module id = "polymer-app">
   <template>
      <style>
         :host {
            color:#33ACC9;
         }
      </style>
      <h2>Hello...[[myval]]!</h2>	
  </template>

  <script>
      class PolymerApp extends Polymer.Element {
         static get is() { return 'polymer-app'; }
         static get properties() {
            return {
               myval: {
                  type: String, value: 'Welcome to Tutorialspoint!!!'
               }
            };
         }
      }

      window.customElements.define(PolymerApp.is, PolymerApp);
   </script>
</dom-module>
```

Run the application as shown in the previous [chapter](/polymer/polymer_custom_elements.htm) and navigate to `http://127.0.0.1:8000/`. Following will be the output.

![Polymer Shadow DOM Styling](img/ae21f00359d3c2bc5f0daf89291df530.png)

# Style Slotted Content

It is possible to create `slots` in the template of an element, which are occupied at run time.

## Example

The following example depicts the use of slotted content in the element's template. Create an `index.html` file and add the following code in it.

```html
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "slotted-content.html">
   </head>

   <body>
      <slotted-content>
         <div slot = "text">This is Polymer.JS Slotted Content Example</div>
      </slotted-content> 
   </body>
</html>
```

Now create another file called `slotted-content.html` and include the following code.

```html
<link rel = "import" href = "bower_components/polymer/polymer-element.html">

<dom-module id = "slotted-content">
   <template>
      <style>
         ::slotted(*) {
            font-family: sans-serif;
            color:#E94A9D;
         }
      </style>

      <h2>Hello...[[prop1]]</h2>
      <h3>
         <div><slot name='text'></slot></div>
      </h3>
   </template>

   <script>
      Polymer ({
         is: 'slotted-content', properties: {
            prop1: {
               type: String,
               value: 'Welcome to Tutorialspoint!!',
            },
         },
      });
   </script>
</dom-module>
```

Run the application as shown in the previous example, and navigate to `http://127.0.0.1:8081/`. Following will be the output.

![Polymer Style Slotted Content](img/2d340922ea38b9d3dc268194ce5dae17.png)

# Using Style Modules

You can share the styles between elements along with style modules. Specify the styles in the style module, and share them between the elements.

## Example

The following example shows how to use the style module between the elements. Create an `index.html` file and add the following code in it.

```html
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "style-module.html">
   </head>

   <body>
      <style-module></style-module> 
   </body>
</html>
```

Create another file called `style-module.html` with the following code.

```html
<link rel = "import" href = "bower_components/polymer/polymer-element.html">

<dom-module id = "style-module">
   <template>
      <!-- here, including the imported styles from colors-module page -->
      <style include="colors-module"></style>
      <style>
         :host {
            font-family: sans-serif;
            color: green;    
         }
      </style>

      <h2>Hello...[[prop1]]</h2>
      <p class = "color1">Sharing styles with style modules 1...</p>
      <p class = "color2">Sharing styles with style modules 2...</p>
      <p class = "color3">Sharing styles with style modules 3...</p>
   </template>

   <script>
      Polymer ({
         is: 'style-module', properties: {
            prop1: {
               type: String, value: 'Welcome to Tutorialspoint!!',
            },
         },
      });
   </script>
</dom-module>
```

Now, create a one more file called `colors-module.html`, which provides the style modules to the elements as shown in the following code.

```html
<link rel = "import" href = "bower_components/polymer/polymer-element.html">

<dom-module id = 'colors-module'>
   <template>
      <style>
         p.color1 {
            color: #EA5AA5;
         }
         p.color2 {
            color: #4B61EA;
         }
         p.color3 {
            color: #D3AA0A;
         }
      </style>
   </template>
</dom-module>
```

Run the application and navigate to `http://127.0.0.1:8081/`. Following will be the output.

![Polymer Style Module](img/c0db8175c0e6d18989e493b09986bcf0.png)

# Use Custom Properties

The custom CSS properties can be used to style the appearance of the element in your application using Polymer element. Custom properties provide cascading CSS variables, which can be used outside the environment of custom elements that keep away from scattering the style data through a stylesheet.

The custom properties can be defined similar to standard CSS properties, which inherit from the composed DOM tree. In the previous example, you can see the custom CSS properties defined for the elements.

Under the CSS inheritance, if there is no style defined for an element, then it will inherit style from its parent as shown in the following code.

```html
<link rel = "import" href = "components/polymer/myelement-style.html">
<myelement-style>
   <style is = "myelement-style">
      p {
         color: var(--paper-red-900);
      }
      paper-checkbox {
         --paper-checkbox-checked-color: var(--paper-red-900);
      }
   </style>
</myelement-style>

<body>
   <p><paper-checkbox>Check Here</paper-checkbox></p>
</body>
```

# Annotated Event Listeners

Events are used by the elements that can communicate with state changes of DOM tree to parent elements and uses the standard DOM APIs for creating, dispatching, and listening for events. The `annotated event listeners` are used by Polymer, which defines the event listeners as small chunks of DOM template and can be added to DOM children using `onevent` annotations in the template.

## Example

The following example adds annotated event listeners in the template. Create a file called `index.html` and put the following code in it.

```html
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>
      <link rel = "import" href="bower_components/polymer/polymer.html">
      <link rel = "import" href = "annotated-eventlistners.html">
   </head>

   <body>
      <template id = "myapp" is = "dom-bind">
         //tap event is part of gesture events that fires consistently across both mobile
         //and desktop devices
         <annotated-eventlistners on-tap = "myClick"></annotated-eventlistners>
      </template>

      <script>
         var myval = document.querySelector('#myapp');
         myval.myClick =  function(e) {
            console.log('Hello World!!!');
         };
      </script>
   </body>
</html>
```

## Output

To run the application, navigate to the created project directory and run the following command.

```bash
polymer serve
```

Now open the browser and navigate to `http://127.0.0.1:8000/`. Following will be the output.

![Polymer Annotated Eventlistners](img/184d1b9e181a668593ec915761bda8ae.png)

Click the text to see the result in the console as shown in the following screenshot.

![Polymer Annotated Eventlistners](img/71e9b7678e0ec2ac6e73e8bbd8a5757e.png)

## Custom Events

自定义事件可以使用标准的 `CustomEvent` 构造函数和宿主元素的 `dispatchEvent` 方法来触发。

考虑以下从宿主元素触发自定义事件的示例。打开 `index.html` 文件并在其中添加以下代码。

```
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>
      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "custom-event.html">
   </head>

   <body>
      <custom-event></custom-event>
      <script>
         document.querySelector('custom-event').addEventListener('customValue', function (e) {
            console.log(e.detail.customval); // true
         })
      </script>
   </body>
</html>
```

现在，创建另一个名为 `custom-event.html` 的文件并包含以下代码。

```
<link rel = "import" href = "bower_components/polymer/polymer-element.html">

//it specifies the start of an element's local DOM
<dom-module id = "custom-event">
   <template>
      <h2>Custom Event Example</h2>
      <button on-click = "myClick">Click Here</button>
   </template>

   <script>
      Polymer ({
         is: "custom-event", myClick(e) {
            this.dispatchEvent(new CustomEvent('customValue', {detail: {customval: true}}));
         }
      });
   </script>
</dom-module>
```

### Output

像前面的示例一样运行应用程序并导航到 `http://127.0.0.1:8000/`。输出将如下所示。

![Polymer Custom Events](img/fec33a8b35630800cf58c4726946ec32.png)

现在点击按钮，打开控制台，查看自定义事件的 `true` 值，如下图所示。

![Polymer Custom Events](img/9103b0ebe9a2c7e0bcc070cb79f54ca32.png)

现在继续讨论“事件重定目标”，它指定了事件的目标，该元素可以与监听元素在同一作用域中表示。例如，目标可以被视为主文档中的一个元素，同时在主文档中使用监听器，而不是在影子树中。你可以参考 [Polymer shadow dom styling](/polymer/polymer_shadow_dom_and_styling.htm) 章节获取更多解释和示例。

## Gesture Events

手势事件可用于用户交互，在触摸和移动设备上定义了更好的交互。例如，`tap` 事件是手势事件的一部分，它在移动和桌面设备上都能一致地触发。

你可以参考本章开头解释的手势事件示例，它使用了 `on-tap` 事件，该事件在模板中添加了带注释的事件监听器。

下表列出了不同类型的手势事件类型。

| Sr.No. | Event Type & Description | Properties |
| 1 | `down` 它指定手指/按钮已按下。 |  
*   `x` − 它提供事件的 `clientX` 坐标。

*   `y` − 它提供事件的 `clientY` 坐标。

*   `sourceEvent` − 它指定由 DOM 事件引起的按下操作。

 |
| 2 | `up` 它指定手指/按钮已抬起。 |  
*   `x` − 它提供事件的 `clientX` 坐标。

*   `y` − 它提供事件的 `clientY` 坐标。

*   `sourceEvent` − 它指定由 DOM 事件引起的抬起操作。

 |
| 3 | `tap` 它指定按下和抬起操作的发生。 |  
*   `x` − 它提供事件的 `clientX` 坐标。

*   `y` − 它提供事件的 `clientY` 坐标。

*   `sourceEvent` − 它指定由 DOM 事件引起的点击操作。

 |
| 4 | `track` 它指定按下和抬起操作的发生。 |  
*   `x` − 它提供事件的 `clientX` 坐标。

*   `y` − 它提供事件的 `clientY` 坐标。

*   `state` − 它是一个字符串类型，指定跟踪状态。

*   `dx` − 当你跟踪第一个事件时，它以像素为单位进行水平变化。

*   `dy` − 当你跟踪第一个事件时，它以像素为单位进行垂直变化。

*   `ddx` − 当你跟踪最后一个事件时，它以像素为单位进行水平变化。

*   `ddy` − 当你跟踪最后一个事件时，它以像素为单位进行垂直变化。

*   `hover()` − 它用于确定当前悬停的元素。

 |

### Example

以下示例指定了在模板中使用手势事件类型。创建一个名为 `index.html` 的文件并在其中放置以下代码。

```
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>
      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "gesture-event.html">
   </head>

   <body>
      <gesture-event></gesture-event>
   </body>
</html>
```

现在，创建另一个名为 `gesture-event.html` 的文件并包含以下代码。

```
<link rel = "import" href = "bower_components/polymer/polymer-element.html">

//it specifies the start of an element's local DOM
<dom-module id = "gesture-event">
   <template>
      <style>
         #box {
            width: 200px;
            height: 200px;
            background: #D7D0B7;
         }
      </style>

      <h2>Gesture Event Types Example</h2>
      <div id = "box" on-track = "myClick">{{track_message}}</div>
   </template>

   <script>
      Polymer ({
         is: 'gesture-event', myClick: function(e) {
            switch(e.detail.state) {
               case 'start':
               this.track_message = 'Tracking event started...';
               break;
               case 'track':
                  this.track_message = 'Tracking event is in progress... ' +
                  e.detail.x + ', ' + e.detail.y;
               break;
               case 'end':
                  this.track_message = 'Tracking event ended...';
               break;
            }
         }
      });
   </script>
</dom-module>
```

### Output

像前面的示例一样运行应用程序并导航到 `http://127.0.0.1:8081/`。现在开始在元素中拖动鼠标，它将显示状态，如下图所示。

![Polymer Gesture Events](img/8411743675347aad4736412f7c8ff481.png)

在元素中拖动鼠标后，它将显示事件跟踪的进度，如下图所示。

![Polymer Gesture Events](img/4774782cbd3061bd1edc9b3935525202.png)

当你停止拖动鼠标时，它将结束元素上的跟踪事件，如下图所示。

![Polymer Gesture Events](img/72d6e1350be8f1964bf478fe2149744d.png)

Polymer 允许通过采取不同的操作来观察元素属性的变化，例如：

*   `Observers` − 它在数据更改时调用回调。
*   `Computed Properties` − 它基于其他属性计算虚拟属性，并在输入数据更改时重新计算它们。
*   `Data Bindings` − 它使用注释在数据更改时更新 DOM 节点的属性、属性或文本内容。

## Data Paths

`Path` 是数据系统中的一个字符串，它提供相对于某个作用域的属性或子属性。这个作用域可以是一个宿主元素。路径可以通过数据绑定链接到不同的元素。如果元素之间通过数据绑定连接，数据变更就可以从一个元素传递到另一个元素。

### 示例

```
<dom-module id = "my-profile">
   <template>
      . . .
      <address-card address="{{myAddress}}"></address-card>
   </template>
   . . .
</dom-module>
```

如果 `<address-card>` 位于 `<my-profile>` 元素的本地 DOM 中，那么上述两个路径（`my-profile` 和 `address-card`）就可以通过数据绑定连接起来。

以下是 Polymer.js 中特殊的路径段类型：

*   通配符（`*`）字符可以用作路径中的最后一个段。
*   通过将字符串拼接（splices）作为路径中的最后一个段，可以向给定的数组显示数组变更。
*   数组项路径指示数组中的一个项，数字路径段指定数组索引。

在数据路径中，每个路径段都是一个属性名，它们包括以下两种路径：

*   由点分隔的路径段。例如：`"apple.grapes.orange"`。
*   在字符串数组中，每个数组元素可以是一个路径段或一个点分隔的路径。例如：`["apple","grapes","orange"]`，`["apple.grapes","orange"]`。

## 数据流

### 示例

以下示例指定了数据流的双向绑定。创建一个 `index.html` 文件并添加以下代码。

```
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>
      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "my-element.html">
   </head>

   <body>
      <my-element></my-element>
   </body>
</html>
```

现在创建另一个名为 `my-element.html` 的文件并包含以下代码。

```
<link rel = "import" href = "bower_components/polymer/polymer-element.html">
<link rel = "import" href = "prop-element.html">

//it specifies the start of an element's local DOM
<dom-module id = "my-element">
   <template>
      <prop-element my-prop="{{demoProp}}"></prop-element>
      <p>
         Present value: <span>{{demoProp}}</span>
      </p>
   </template>

   <script>
      Polymer ({
         is: "my-element", properties: {
            demoProp: String
         }
      });
   </script>
</dom-module>
```

接下来，再创建一个名为 `prop-element.html` 的文件并添加以下代码。

```
//it specifies the start of an element's local DOM
<dom-module id = "prop-element">
   <template>
      <button on-click = "onClickFunc">Change value</button>
   </template>

   <script>
      Polymer ({
         is: "prop-element", properties: {
            myProp: {
               type: String,
               notify: true,
               readOnly: true,
               value: 'This is initial value...'
            }
         },
         onClickFunc: function(){
            this._setMyProp('This is new value after clicking the button...');
         }
      });
   </script>
</dom-module>
```

### 输出

像前面章节所示运行应用程序，并导航到 `http://127.0.0.1:8081/`。输出将如下所示。

![Polymer Data Flow Example](img/87a0c52c1d46a123586c25ee69962653.png)

点击按钮后，它将改变值，如下图所示。

![Polymer Data Flow Example](img/ad55516faed89ab938ef6c358a35714b.png)

## 链接两个路径

你可以使用 `linkPaths` 方法将两个路径链接到同一个对象，并需要使用数据绑定在元素之间生成变更。

### 示例

```
linkPaths('myTeam', 'players.5');
```

可以使用 `unlinkPaths` 方法移除路径链接，如下所示：

```
unlinkPaths('myTeam');
```

### 观察者

对元素数据发生的可观察变更会调用称为观察者的方法。以下是观察者的类型。

*   简单观察者用于观察单个属性。
*   复杂观察者用于观察多个属性或路径。

## 数据绑定

数据绑定可用于将元素的属性或特性从其本地 DOM 中的宿主元素连接起来。可以通过向 DOM 模板添加注解来创建数据绑定，如以下代码所示。

```
<dom-module id = "myhost-element">
   <template>
      <target-element target-property = "{{myhostProperty}}"></target-element>
   </template>
</dom-module>
```

本地 DOM 模板中数据绑定的结构如下所示：

```
property-name=annotation-or-compound-binding
```

或

```
attribute-name$=annotation-or-compound-binding
```

绑定的左侧指定目标属性或特性，而绑定的右侧指定绑定注解或复合绑定。绑定注解中的文本用双花括号（`{{ }}`）或双方括号（`[[ ]]`）分隔符括起来，复合绑定包括一个或多个字符串字面量绑定注解。

以下是与数据绑定用例一起使用的辅助元素：

*   `Template Repeater` − 为数组中的每个项创建模板内容的一个实例。
*   `Array Selector` − 它为结构化数据的数组提供选择状态。
*   `Conditional Template` − 如果条件为真，你可以识别内容。
*   `Auto-binding Template` − 它指定在 Polymer 元素之外的数据绑定。

如果辅助元素更新了 DOM 树，DOM 树会触发一个 `dom-change` 事件。有时，你可以通过更改模型数据来与 DOM 交互，而不是与创建的节点交互。因此，你可以使用 `dom-change` 事件直接访问节点。