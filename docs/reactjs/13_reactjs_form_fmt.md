# ReactJS - 表单编程

表单编程的本质需要维护状态。因为，当用户与表单交互时，输入字段信息将会发生变化。但正如我们之前了解到的，React 库本身并不存储或维护任何状态信息，组件必须使用状态管理 api 来管理状态。考虑到这一点，React 提供了两种类型的组件来支持表单编程。

*   `受控组件` - 在受控组件中，React 为所有输入元素提供特殊属性、值并控制输入元素。`value` 属性可用于获取和设置输入元素的值。它必须与组件的状态同步。

*   `不受控组件` - 在不受控组件中，React 为表单编程提供最低限度的支持。它必须使用 `Ref` 概念（另一个在运行时获取 React 组件中的 DOM 元素的 React 概念）来进行表单编程。

让我们在本章中学习使用受控和非受控组件的表单编程。

*   [`受控元件`](/reactjs/reactjs_controlled_component.htm)

*   [`不受控制的组件`](/reactjs/reactjs_uncontrolled_component.htm)

*   [`福米克`](/reactjs/reactjs_formik.htm)

```
if (condVar > someVal) {console.log("xxx")}
```