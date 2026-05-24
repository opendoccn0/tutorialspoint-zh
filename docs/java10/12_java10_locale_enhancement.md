# Java 10 - 区域设置增强

## JEP 314 - Unicode 语言标签扩展

[Java 7 引入了对BCP 47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt)语言标签的支持。但这种 unicode 区域设置扩展仅限于日历和数字。在 Java 10 中，更新了*java.util.Locale和相关类，以实现*[LDML 规范](https://www.unicode.org/reports/tr35/tr35.html#Locale_Extension_Key_and_Type_Data)中指定的其他 unicode 扩展。添加了以下附加扩展。

*   **cu** - 货币类型

*   **fw** - 一周的第一天

*   **rg** - 区域覆盖

*   **tz** - 时区

以下 API 已更新。

```
java.text.DateFormat::get*Instance
java.text.DateFormatSymbols::getInstance
java.text.DecimalFormatSymbols::getInstance
java.text.NumberFormat::get*Instance
java.time.format.DateTimeFormatter::localizedBy
java.time.format.DateTimeFormatterBuilder::getLocalizedDateTimePattern
java.time.format.DecimalStyle::of
java.time.temporal.WeekFields::of
java.util.Calendar::{getFirstDayOfWeek,getMinimalDaysInWeek}
java.util.Currency::getInstance
java.util.Locale::getDisplayName
java.util.spi.LocaleNameProvider

```