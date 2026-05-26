# Espresso 测试框架 - 测试记录器

编写测试用例是一项乏味的工作。尽管 `espresso` 提供了非常简单且灵活的 API，但编写测试用例可能是一项懒惰且耗时的任务。为了克服这个问题，`Android studio` 提供了记录和生成 `espresso` 测试用例的功能。`记录Espresso测试`可在`“运行”`菜单下找到。

## 记录测试用例步骤

让我们按照下面描述的步骤在`HelloWorldApp`中记录一个简单的测试用例：

*   打开 `Android studio`，然后打开`HelloWorldApp`应用程序。
*   单击`运行` → `记录 Espresso测试`并选择`MainActivity`。
*   录音机截图如下：

![录音机截图](img/d30a9cd996c7ba5b7711b4767f28b2a6.png)

*   单击`添加断言`。它将打开应用程序屏幕，如下所示：

![屏幕如图所示](img/11733c7f49a2642712825208a47e1f9c.png)

*   单击`你好世界！`。`选择文本视图`的`记录器`屏幕如下：

![录音机屏幕](img/641777a88f20d14704b801d62a33b41c.png)

*   再次单击`保存断言`。这将保存断言并显示如下：

![断言](img/6ed08e21e628ee98d6b2c795ef660bc5.png)

*   单击`“确定”`。它将打开一个新窗口并询问测试用例的名称。默认名称为`MainActivityTest`。
*   如有必要，更改测试用例名称。
*   再次单击`“确定”`。这将生成一个文件`MainActivityTest`，其中包含我们记录的测试用例。完整的编码如下：

```java
package com.tutorialspoint.espressosamples.helloworldapp;

import android.view.View;
import android.view.ViewGroup;
import android.view.ViewParent;

import org.hamcrest.Description;
import org.hamcrest.Matcher;
import org.hamcrest.TypeSafeMatcher;
import org.junit.Rule;
import org.junit.Test;
import org.junit.runner.RunWith;

import androidx.test.espresso.ViewInteraction;
import androidx.test.filters.LargeTest;
import androidx.test.rule.ActivityTestRule;
import androidx.test.runner.AndroidJUnit4;

import static androidx.test.espresso.Espresso.onView;
import static androidx.test.espresso.assertion.ViewAssertions.matches;
import static androidx.test.espresso.matcher.ViewMatchers.isDisplayed;
import static androidx.test.espresso.matcher.ViewMatchers.withId;
import static androidx.test.espresso.matcher.ViewMatchers.withText;
import static org.hamcrest.Matchers.allOf;

@LargeTest
@RunWith(AndroidJUnit4.class)
public class MainActivityTest {
   @Rule
   public ActivityTestRule<MainActivity> mActivityTestRule = new ActivityTestRule<>(MainActivity.class);
   @Test
   public void mainActivityTest() {
      ViewInteraction textView = onView(
         allOf(withId(R.id.textView_hello), withText("Hello World!"),
         childAtPosition(childAtPosition(withId(android.R.id.content),
         0),0),isDisplayed()));
      textView.check(matches(withText("Hello World!")));
   }
   private static Matcher<View> childAtPosition(
      final Matcher<View> parentMatcher, final int position) {
      return new TypeSafeMatcher<View>() {
         @Override
         public void describeTo(Description description) {
            description.appendText("Child at position " + position + " in parent ");
            parentMatcher.describeTo(description);
         }
         @Override
         public boolean matchesSafely(View view) {
            ViewParent parent = view.getParent();
            return parent instanceof ViewGroup &&
               parentMatcher.matches(parent)&& view.equals(((ViewGroup)
               parent).getChildAt(position));
         }
      };
   }
}
```

*   最后，使用上下文菜单运行测试并检查测试用例是否运行。