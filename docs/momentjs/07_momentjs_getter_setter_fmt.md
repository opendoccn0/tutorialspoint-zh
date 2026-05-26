# MomentJS - Getter/Setter

MomentJS 有许多方法来获取/设置日期输入。Get将允许我们读取所需的输入单元，而set将允许我们修改输入单元。本章详细讨论当前要使用的 get/set 方法。

## 可用的获取/设置方法

下表显示了可用的获取/设置方法 -

| 方法 | 句法 |
| :--- | :--- |
| [`millisecond()`](/momentjs/momentjs_millisecond.htm) | `moment().millisecond(Number)`; `moment().millisecond()`; `moment().milliseconds(Number)`; `moment().milliseconds()`; |
| [`second()`](/momentjs/momentjs_second.htm) | `moment().second(Number)`; `moment().second()`; `moment().seconds(Number)`; `moment().seconds()`; |
| [`minute()`](/momentjs/momentjs_minute.htm) | `moment().minute(Number)`; `moment().minute()`; `moment().minutes(Number)`; `moment().minutes()`; |
| [`hour()`](/momentjs/momentjs_hour.htm) | `moment().hour(Number)`; `moment().hour()`; `moment().hours(Number)`; `moment().hours()`; |
| [`day()`](/momentjs/momentjs_day_of_week.htm) | `moment().day(Number|String)`; `moment().day()`; `moment().days(Number|String)`; `moment().days()`; |
| [`date()`](/momentjs/momentjs_date_of_month.htm) | `moment().date(Number)`; `moment().date()`; `moment().dates(Number)`; `moment().dates()`; |
| [`dayOfYear()`](/momentjs/momentjs_day_of_year.htm) | `moment().dayOfYear(Number)`; `moment().dayOfYear()`; |
| [`week()`](/momentjs/momentjs_week_of_year.htm) | `moment().week(Number)`; `moment().week()`; `moment().weeks(Number)`; `moment().weeks()`; |
| [`isoWeek()`](/momentjs/momentjs_week_of_yeariso.htm) | `moment().isoWeek(Number)`; `moment().isoWeek()`; `moment().isoWeeks(Number)`; `moment().isoWeeks()`; |
| [`month()`](/momentjs/momentjs_month.htm) | `moment().month(Number|String)`; `moment().month()`; |
| [`quarter()`](/momentjs/momentjs_quarter.htm) | `moment().quarter()`; `moment().quarter(Number)`; `moment().quarters()`; `moment().quarters(Number)`; |
| [`year()`](/momentjs/momentjs_year.htm) | `moment().year(Number)`; `moment().year()`; |
| `weekYear()` | `moment().weekYear(Number)`; `moment().weekYear()`; |
| `weeksInYear()` | `moment().weeksInYear()`; |
| [`get()`](/momentjs/momentjs_get.htm) | `moment().get('year')`; `moment().get('month')`; `moment().get('date')`; `moment().get('hour')`; `moment().get('minute')`; `moment().get('second')`; `moment().get('millisecond')`; |
| [`set()`](/momentjs/momentjs_set.htm) | `moment().set(String, Int)`; `moment().set(Object(String, Int))`; |
| [`max()`](/momentjs/momentjs_maximum.htm) | `moment.max(moment[, moment...])`; `moment.max(Moment[])`; |
| [`min()`](/momentjs/momentjs_minimum.htm) | `moment.min(moment[, moment...])`; `moment.min(moment[])`; |