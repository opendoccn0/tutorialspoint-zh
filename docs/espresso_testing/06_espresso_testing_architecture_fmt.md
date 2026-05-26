# Espresso 测试框架 - 架构

在本章中，让我们学习 espresso 测试框架的术语、如何编写简单的 espresso 测试用例以及 espresso 测试框架的完整工作流程或架构。

## 概述

Espresso 提供了大量的类来测试 Android 应用程序的用户界面和用户交互。它们可以分为以下五类 -

### JUnit 运行程序

Android 测试框架提供了一个运行程序 `AndroidJUnitRunner` 来运行以 JUnit3 和 JUnit4 风格的测试用例编写的 espresso 测试用例。它特定于 Android 应用程序，它透明地处理在实际设备或模拟器中加载 espresso 测试用例和被测应用程序，执行测试用例并报告测试用例的结果。要在测试用例中使用 `AndroidJUnitRunner`，我们需要使用 `@RunWith` 注释来注释测试类，然后传递 `AndroidJUnitRunner` 参数，如下所示 -

```java
@RunWith(AndroidJUnit4.class)
public class ExampleInstrumentedTest {
}
```

### JUnit 规则

Android 测试框架提供了一个规则 `ActivityTestRule`，用于在执行测试用例之前启动 Android 活动。它在用 `@Test` 和 `@Before` 注释的每个方法之前启动活动。它将在用 `@After` 注释的方法之后终止活动。示例代码如下，

```java
@Rule
public ActivityTestRule<MainActivity> mActivityTestRule = new ActivityTestRule<>(MainActivity.class);
```

在这里，`MainActivity` 是在运行测试用例之前启动并在特定测试用例运行之后销毁的活动。

### 视图匹配器

Espresso 提供了大量的视图匹配器类（在 `androidx.test.espresso.matcher.ViewMatchers` 包中）来匹配和查找 Android 活动屏幕的视图层次结构中的 UI 元素/视图。`Espresso` 的 `onView` 方法采用 `Matcher`（视图匹配器）类型的单个参数，查找相应的 UI 视图并返回相应的 `ViewInteraction` 对象。`onView` 方法返回的 `ViewInteraction` 对象可以进一步用于调用诸如单击匹配视图之类的操作，或者可以用于断言匹配视图。用于查找带有文本“Hello World!”的视图的示例代码如下，

```java
ViewInteraction viewInteraction = Espresso.onView(withText("Hello World!"));
```

这里，`withText` 是一个匹配器，它可以用来匹配具有文本“Hello World!”的 UI 视图。

### 视图动作

Espresso 提供了大量的视图操作类（在 `androidx.test.espresso.action.ViewActions` 中）来调用所选/匹配视图上的不同操作。一旦 `onView` 匹配并返回 `ViewInteraction` 对象，就可以通过调用 `ViewInteraction` 对象的 `perform` 方法来调用任何操作，并传递适当的视图操作。单击匹配视图的示例代码如下，

```java
ViewInteraction viewInteraction = Espresso.onView(withText("Hello World!"));
viewInteraction.perform(click());
```

这里，将调用匹配视图的单击操作。

### 视图断言

与视图匹配器和视图操作类似，Espresso 提供了大量的视图断言（在 `androidx.test.espresso.assertion.ViewAssertions` 包中）来断言匹配的视图是我们所期望的。一旦 `onView` 匹配并返回 `ViewInteraction` 对象，就可以使用 `ViewInteraction` 的 `check` 方法通过传递适当的视图断言来检查任何断言。断言匹配视图的示例代码如下，

```java
ViewInteraction viewInteraction = Espresso.onView(withText("Hello World!"));
viewInteraction.check(matches(withId(R.id.text_view)));
```

在这里，`matches` 接受视图匹配器并返回视图断言，可以通过 `ViewInteraction` 的 `check` 方法检查。

## Espresso 测试框架的工作流程

让我们了解 espresso 测试框架的工作原理以及它如何提供选项以简单灵活的方式进行任何类型的用户交互。Espresso 测试用例的工作流程如下所述，

*   正如我们之前了解到的，Android JUnit 运行器 `AndroidJUnit4` 将运行 android 测试用例。espresso 测试用例需要用 `@RunWith(AndroidJUnit4.class)` 进行标记。首先，`AndroidJUnit4` 将准备运行测试用例的环境。它启动连接的 Android 设备或模拟器，安装应用程序并确保要测试的应用程序处于就绪状态。它将运行测试用例并报告结果。
*   Espresso 至少需要一个 `ActivityTestRule` 类型的 `JUnit` 规则来指定活动。`Android JUnit` 运行程序将使用 `ActivityTestRule` 启动要启动的活动。
*   每个测试用例都需要至少一个 `onView` 或 `onData`（用于查找基于数据的视图，如 `AdapterView`）方法调用来匹配和查找所需的视图。`onView` 或 `onData` 返回 `ViewInteraction` 对象。
*   返回 `ViewInteraction` 对象后，我们可以调用所选视图的操作，或者使用断言检查该视图是否为我们期望的视图。
*   可以通过传递任何一个可用的视图操作，使用 `ViewInteraction` 对象的 `perform` 方法来调用操作。
*   可以通过传递任何一个可用的视图断言，使用 `ViewInteraction` 对象的 `check` 方法来调用断言。

工作流程的图示如下：

![工作流程](img/0335a9400f8c431af2b4c28367d45413.png)

## 示例——视图断言

让我们编写一个简单的测试用例来查找包含“Hello World!”的文本视图。我们的“HelloWorldApp”应用程序中的文本，然后使用视图断言对其进行断言。完整代码如下，

```java
package com.tutorialspoint.espressosamples.helloworldapp;

import android.content.Context;
import androidx.test.InstrumentationRegistry;
import androidx.test.rule.ActivityTestRule;
import androidx.test.runner.AndroidJUnit4;
import org.junit.Rule;
import org.junit.Test;
import org.junit.runner.RunWith;
import static androidx.test.espresso.Espresso.onView;
import static androidx.test.espresso.matcher.ViewMatchers.withText;
import static androidx.test.espresso.assertion.ViewAssertions.matches;
import static org.junit.Assert.*;

/**
 * Instrumented test, which will execute on an Android device.
 *
 * @see <a href="http://d.android.com/tools/testing">Testing documentation</a>
 */
@RunWith(AndroidJUnit4.class)
public class ExampleInstrumentedTest {
    @Rule
    public ActivityTestRule<MainActivity> mActivityTestRule = new ActivityTestRule<>(MainActivity.class);

    @Test
    public void view_isCorrect() {
        onView(withText("Hello World!")).check(matches(isDisplayed()));
    }

    @Test
    public void useAppContext() {
        // Context of the app under test.
        Context appContext = InstrumentationRegistry.getTargetContext();
        assertEquals("com.tutorialspoint.espressosamples.helloworldapp", appContext.getPackageName());
    }
}
```

在这里，我们使用 `withText` 视图匹配器来查找具有“Hello World!”的文本视图。text 并匹配视图断言以断言文本视图已正确显示。一旦在 Android Studio 中调用测试用例，它将运行测试用例并报告成功消息，如下所示。

### view_isCorrect 的测试用例

![测试用例](img/cf89924a4f2c2043531c73298a63cddd.png)