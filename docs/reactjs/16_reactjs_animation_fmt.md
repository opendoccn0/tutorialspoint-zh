# ReactJS - 动画

动画是现代 Web 应用程序的一个令人兴奋的功能。它给应用程序带来耳目一新的感觉。React 社区提供了许多优秀的基于 React 的动画库，如 React Motion、React Reveal、react-animations 等，React 本身也提供了一个动画库，`React Transition Group`作为早期的附加选项。它是一个独立的库，增强了该库的早期版本。本章我们来学习`React Transition Group`动画库。

## 反应过渡组

`React Transition Group`库是动画的简单实现。它不做任何开箱即用的动画。相反，它公开了核心动画相关信息。每个动画基本上都是元素从一种状态到另一种状态的转换。该库公开了每个元素的最小可能状态，如下所示 -
*   进入
*   已进入
*   退出
*   退出

该库提供了为每种状态设置 CSS 样式的选项，并在元素从一种状态移动到另一种状态时根据样式对元素进行动画处理。该库提供了 props 来设置元素的当前状态。如果`in` props 值为 true，则意味着元素正在从*进入*状态移动到*退出*状态。如果 props 值为 false，则意味着该元素正在从退出状态移动到退出状态。

## 过渡

`Transition`是`React Transition Group`提供的用于对元素进行动画处理的基本组件。让我们创建一个简单的应用程序，并尝试使用`Transition`元素淡入/淡出元素。

首先，按照创建 React 应用程序章节中的说明，使用`Create React App`或`Rollup`捆绑器创建一个新的`React`应用程序，`react-animation-app`。

接下来，安装`React Transition Group`库。

```bash
cd /go/to/project 
npm install react-transition-group --save
```

接下来，在您喜欢的编辑器中打开应用程序。

接下来，在应用程序的根目录下创建`src`文件夹。

接下来，在`src`文件夹下创建`Components`文件夹。

接下来，在`src/components`文件夹下创建一个文件`HelloWorld.js`并开始编辑。

接下来，导入`React`和动画库。

```javascript
import React from 'react'; 
import { Transition } from 'react-transition-group'
```

接下来，创建`HelloWorld`组件。

```javascript
class HelloWorld extends React.Component {
   constructor(props) {
      super(props);
   }
}
```

接下来，在构造函数中将与转换相关的样式定义为 JavaScript 对象。

```javascript
this.duration = 2000;
this.defaultStyle = {
   transition: `opacity ${this.duration}ms ease-in-out`,
   opacity: 0,
}
this.transitionStyles = {
   entering: { opacity: 1 },
   entered: { opacity: 1 },
   exiting: { opacity: 0 },
   exited: { opacity: 0 },
};
```

这里，
*   `defaultStyles`设置过渡动画
*   `transitionStyles`设置各种状态的样式

接下来，在构造函数中设置元素的初始状态。

```javascript
this.state = { 
   inProp: true 
}
```

接下来，通过每 3 秒更改`inProp`值来模拟动画。

```javascript
setInterval(() => {
   this.setState((state, props) => {
      let newState = {
         inProp: !state.inProp
      };
      return newState;
   })
}, 3000);
```

接下来，创建一个`render`函数。

```javascript
render() { 
   return ( 
   ); 
}
```

接下来，添加`Transition`组件。使用`this.state.inProp`作为`in` prop ，使用`this.duration`作为`timeout` prop。转换组件需要一个返回用户界面的函数。它基本上是一个*渲染道具*。

```javascript
render() {
   return (
      <Transition in={this.state.inProp} timeout={this.duration}>
         {state => ({
            ... component's user interface.
         })
      </Transition>
   );
}
```

接下来，在容器内编写组件用户界面并设置容器的`defaultStyle`和`transitionStyles`。

```javascript
render() {
   return (
      <Transition in={this.state.inProp} timeout={this.duration}>
         {state => (
            <div style={{
               ...this.defaultStyle,
               ...this.transitionStyles[state]
            }}>
               <h1>Hello World!</h1>
            </div>
         )}
      </Transition>
   );
}
```

最后，暴露组件。

```javascript
export default HelloWorld
```

该组件的完整源代码如下 -

```javascript
import React from "react";
import { Transition } from 'react-transition-group';

class HelloWorld extends React.Component {
   constructor(props) {
      super(props);
      this.duration = 2000;
      this.defaultStyle = {
         transition: `opacity ${this.duration}ms ease-in-out`,
         opacity: 0,
      }
      this.transitionStyles = {
         entering: { opacity: 1 },
         entered: { opacity: 1 },
         exiting: { opacity: 0 },
         exited: { opacity: 0 },
      };
      this.state = {
         inProp: true
      }
      setInterval(() => {
         this.setState((state, props) => {
            let newState = {
               inProp: !state.inProp
            };
            return newState;
         })
      }, 3000);
   }
   render() {
      return (
         <Transition in={this.state.inProp} timeout={this.duration}>
            {state => (
               <div style={{
                  ...this.defaultStyle,
                  ...this.transitionStyles[state]
               }}>
                  <h1>Hello World!</h1>
               </div>
            )}
         </Transition>
      );
   }
}
export default HelloWorld;
```

接下来，在`src`文件夹下创建一个文件`index.js`并使用`HelloWorld`组件。

```javascript
import React from 'react';
import ReactDOM from 'react-dom';
import HelloWorld from './components/HelloWorld';

ReactDOM.render(
   <React.StrictMode>
      <HelloWorld />
   </React.StrictMode>,
   document.getElementById('root')
);
```

最后，在根文件夹下创建一个`public`文件夹，并创建`index.html`文件。

```html
<!DOCTYPE html>
<html lang="en">
   <head>
      <meta charset="utf-8">
      <title>React Containment App</title>
   </head>
   <body>
      <div id="root"></div>
      <script type="text/JavaScript" src="./index.js"></script>
   </body>
</html>
```

接下来，使用 npm 命令为应用程序提供服务。

```bash
npm start
```

接下来，打开浏览器并在地址栏中输入`http://localhost:3000`并按回车键。

单击删除链接将从 redux 存储中删除该项目。

![动画片](img/8b6b838e07cc6d3de52f331da72563c4.png)

## CSS过渡

`CSSTransition`构建在`Transition`组件之上，并通过引入`classNames`属性来改进`Transition`组件。`classNames` prop 指的是用于元素各种状态的 css 类名称。

例如，`classNames=hello` prop 引用下面的 css 类。

```css
.hello-enter {
   opacity: 0;
}
.hello-enter-active {
   opacity: 1;
   transition: opacity 200ms;
}
.hello-exit {
   opacity: 1;
}
.hello-exit-active {
   opacity: 0;
   transition: opacity 200ms;
}
```

### 创建 HelloWorldCSSTransition 组件

让我们使用`CSSTransition`组件创建一个新组件`HelloWorldCSSTransition`。

首先，在您最喜欢的编辑器中打开我们的`react-animation-app`应用程序。

接下来，在`src/components`文件夹下创建一个新文件`HelloWorldCSSTransition.css`并输入过渡类。

```css
.hello-enter {
   opacity: 1;
   transition: opacity 2000ms ease-in-out;
}
.hello-enter-active {
   opacity: 1;
   transition: opacity 2000ms ease-in-out;
}
.hello-exit {
   opacity: 0;
   transition: opacity 2000ms ease-in-out;
}
.hello-exit-active {
   opacity: 0;
   transition: opacity 2000ms ease-in-out;
}
```

接下来，在`src/components`文件夹下创建一个新文件`HelloWorldCSSTransition.js`并开始编辑。

接下来，导入`React`和动画库。

```javascript
import React from 'react'; 
import { CSSTransition } from 'react-transition-group'
```

接下来，导入`HelloWorldCSSTransition.css`。

```javascript
import './HelloWorldCSSTransition.css'
```

接下来，创建`HelloWorld`组件。

```javascript
class HelloWorldCSSTransition extends React.Component {
   constructor(props) {
      super(props);
   }
}
```

接下来，在构造函数中定义转换的持续时间。

```javascript
this.duration = 2000;
```

接下来，在构造函数中设置元素的初始状态。

```javascript
this.state = { 
   inProp: true 
}
```

接下来，通过每 3 秒更改 `inProp` 值来模拟动画。

```javascript
setInterval(() => {
   this.setState((state, props) => {
      let newState = {
         inProp: !state.inProp
      };
      return newState;
   })
}, 3000);
```

接下来，创建一个`render`函数。

```javascript
render() { 
   return (
   ); 
}
```

接下来，添加`CSSTransition`组件。使用`this.state.inProp`作为 `in` 属性，使用`this.duration`作为`timeout`属性，使用`hello`作为`classNames`属性。`CSSTransition`组件期望用户界面作为子属性。

```javascript
render() {
   return (
      <CSSTransition in={this.state.inProp} timeout={this.duration} 
         classNames="hello">
         // ... user interface code ...   
      </CSSTransition>
   );
}
```

接下来，编写组件用户界面。

```javascript
render() {
   return (
       <CSSTransition in={this.state.inProp} timeout={this.duration} 
      classNames="hello">
      <div>
          <h1>Hello World!</h1>
      </div>
       </CSSTransition>
   );
}
```

最后，暴露组件。

```javascript
export default HelloWorldCSSTransition;
```

该组件的完整源代码如下：

```javascript
import React from 'react';
import { CSSTransition } from 'react-transition-group'
import './HelloWorldCSSTransition.css' 

class HelloWorldCSSTransition extends React.Component {
   constructor(props) {
      super(props);
      this.duration = 2000;
      this.state = {
         inProp: true
      }
      setInterval(() => {
         this.setState((state, props) => {
            let newState = {
               inProp: !state.inProp
            };
            return newState;
         })
      }, 3000);
   }
   render() {
      return (
         <CSSTransition in={this.state.inProp} timeout={this.duration} 
            classNames="hello">
            <div>
               <h1>Hello World!</h1>
            </div>
         </CSSTransition>
      );
   }
}
export default HelloWorldCSSTransition;
```

### 在应用中使用组件

接下来，在`src`文件夹下创建一个文件`index.js`并使用`HelloWorld`组件。

```javascript
import React from 'react';
import ReactDOM from 'react-dom';
import HelloWorldCSSTransition from './components/HelloWorldCSSTransition';

ReactDOM.render(
   <React.StrictMode>
      <HelloWorldCSSTransition />
   </React.StrictMode>,
   document.getElementById('root')
);
```

接下来，使用 `npm` 命令为应用程序提供服务。

```bash
npm start
```

接下来，打开浏览器并在地址栏中输入`http://localhost:3000`并按回车键。

该消息每 3 秒就会淡入和淡出一次。

![动画片](img/8b6b838e07cc6d3de52f331da72563c4.png)

## 过渡集团

`TransitionGroup`是一个容器组件，它管理一个列表中的多个过渡组件。例如，虽然列表中的每个项目都使用`CSSTransition`，但`TransitionGroup`可用于对所有项目进行分组以实现正确的动画。

```jsx
<TransitionGroup>
   {items.map(({ id, text }) => (
      <CSSTransition key={id} timeout={500} classNames="item" >
         <Button
            onClick={() =>
               setItems(items =>
                  items.filter(item => item.id !== id)
               )
            }
            >
            &times;
         </Button>
         {text}
      </CSSTransition>
   ))}
</TransitionGroup>
```