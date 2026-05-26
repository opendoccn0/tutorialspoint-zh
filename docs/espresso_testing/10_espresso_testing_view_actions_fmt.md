# Espresso 测试框架 - 查看操作

如前所述，视图操作会自动执行 Android 应用程序中用户可执行的所有可能操作。Espresso `onView` 和 `onData` 提供了 `perform` 方法，该方法接受视图操作并在测试环境中调用/自动执行相应的用户操作。例如，`click()` 是一个视图操作，当传递给 `onView(withId(R.id.myButton)).perform(click())` 方法时，将触发按钮的单击事件（id：“myButton”）在测试环境中。

在本章中，让我们了解 espresso 测试框架提供的视图操作。

## `typeText()`

`typeText()` 接受一个 `String` 类型的参数（文本）并返回一个视图操作。返回的视图操作将提供的文本键入视图中。在放置文本之前，它会点击视图一次。如果内容已经包含文本，则可以将其放置在任意位置。

```java
onView(withId(R.id.text_view)).perform(typeText("Hello World!"))
```

## `typeTextIntoFocusedView()`

`typeTextIntoFocusedView()` 与 `typeText()` 类似，只不过它将文本放置在视图中光标位置的旁边。

```java
onView(withId(R.id.text_view)).perform(typeTextIntoFocusedView("Hello World!"))
```

## `replaceText()`

`replaceText()` 与 `typeText()` 类似，只不过它替换了视图的内容。

```java
onView(withId(R.id.text_view)).perform(replaceText("Hello World!"))
```

## `clearText()`

`clearText()` 没有参数并返回一个视图操作，该操作将清除视图中的文本。

```java
onView(withId(R.id.text_view)).perform(clearText())
```

## `pressKey()`

`pressKey()` 接受按键代码（例如 `KeyEvent.KEYCODE_ENTER`）并返回一个视图动作，该动作将按下与按键代码相对应的按键。

```java
onView(withId(R.id.text_view)).perform(typeText("Hello World!"), pressKey(KeyEvent.KEYCODE_ENTER))
```

## `pressMenuKey()`

`pressMenuKey()` 没有参数并返回一个视图操作，该操作将按下硬件菜单键。

```java
onView(withId(R.id.text_view)).perform(typeText("Hello World!"), pressKey(KeyEvent.KEYCODE_ENTER), pressMenuKey())
```

## `closeSoftKeyboard()`

`closeSoftKeyboard()` 没有参数，并返回一个视图操作，如果打开了键盘，该操作将关闭键盘。

```java
onView(withId(R.id.text_view)).perform(typeText("Hello World!"), closeSoftKeyboard())
```

## `click()`

`click()` 没有参数并返回一个视图操作，该操作将调用视图的单击操作。

```java
onView(withId(R.id.button)).perform(click())
```

## `doubleClick()`

`doubleClick()` 没有参数并返回一个视图操作，该操作将调用视图的双击操作。

```java
onView(withId(R.id.button)).perform(doubleClick())
```

## `longClick()`

`longClick()` 没有参数并返回一个视图操作，该操作将调用视图的长按操作。

```java
onView(withId(R.id.button)).perform(longClick())
```

## `pressBack()`

`pressBack()` 没有参数并返回一个视图操作，该操作将单击后退按钮。

```java
onView(withId(R.id.button)).perform(pressBack())
```

## `pressBackUnconditionally()`

`pressBackUnconditionally()` 没有参数并返回一个视图操作，该操作将单击后退按钮，并且如果后退按钮操作退出应用程序本身，则不会引发异常。

```java
onView(withId(R.id.button)).perform(pressBackUnconditionally())
```

## `openLink()`

`openLink()` 有两个参数。第一个参数（链接文本）是 `Matcher` 类型，引用 HTML 锚标记的文本。第二个参数 (url) 是 `Matcher` 类型，引用 HTML 锚标记的 url。它仅适用于 `TextView`。它返回一个视图操作，该操作收集文本视图内容中可用的所有 HTML 锚标记，找到与第一个参数（链接文本）和第二个参数（url）匹配的锚标记，最后打开相应的 url。让我们考虑一个文本视图，其内容为：

```xml
<a href="http://www.google.com/">copyright</a>
```

然后，可以使用以下测试用例打开并 TestLink，

```java
onView(withId(R.id.text_view)).perform(openLink(is("copyright"), is(Uri.parse("http://www.google.com/"))))
```

这里，`openLink` 将获取文本视图的内容，找到具有版权的链接作为文本，[www.google.com](https://www.google.com/) 作为 url，并在浏览器中打开该 url。

## `openLinkWithText()`

`openLinkWithText()` 有一个参数，该参数可以是 `String` 类型或 `Matcher` 类型。它只是 `openLink` 方法的捷径。

```java
onView(withId(R.id.text_view)).perform(openLinkWithText("copyright"))
```

## `openLinkWithUri()`

`openLinkWithUri()` 有一个参数，该参数可以是 `String` 类型或 `Matcher` 类型。它只是 `openLink` 方法的快捷方式。

```java
onView(withId(R.id.text_view)).perform(openLinkWithUri("http://www.google.com/"))
```

## `pressImeActionButton()`

`pressImeActionButton()` 没有参数并返回一个视图操作，该操作将执行 `android:imeOptions` 配置中设置的操作。例如，如果 `android:imeOptions` 等于 `actionNext`，这会将光标移动到屏幕中下一个可能的 `EditText` 视图。

```java
onView(withId(R.id.text_view)).perform(pressImeActionButton())
```

## `scrollTo()`

`scrollTo()` 没有参数并返回一个视图操作，该操作将在屏幕上滚动匹配的 `scrollView`。

```java
onView(withId(R.id.scrollView)).perform(scrollTo())
```

## `swipeDown()`

`swipeDown()` 没有参数并返回一个视图操作，该操作将触发屏幕上的向下滑动操作。

```java
onView(withId(R.id.root)).perform(swipeDown())
```

## `swipeUp()`

`swipeUp()` 没有参数并返回一个视图操作，它将触发屏幕上的向上滑动操作。

```java
onView(withId(R.id.root)).perform(swipeUp())
```

## `swipeRight()`

`swipeRight()` 没有参数并返回一个视图操作，该操作将在屏幕上触发向右滑动操作。

```java
onView(withId(R.id.root)).perform(swipeRight())
```

## `swipeLeft()`

`swipeLeft()` 没有参数并返回一个视图操作，该操作将触发屏幕上向左滑动的操作。

```java
onView(withId(R.id.root)).perform(swipeLeft())
```