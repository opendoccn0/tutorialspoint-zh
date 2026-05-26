# MomentJS - 国际化

国际化是 MomentJS 的重要特性之一。您可以根据本地化（即根据国家/地区）显示日期和时间。如果需要，可以将区域设置应用于特定时刻。

本章详细讨论如何在全局、本地应用区域设置、使用 Node.js 处理区域设置、在浏览器中、获取所需区域设置中的单位（月、工作日等）等。

## 区域设置概述

| 序号 | 区域设置和描述 |
| :--- | :--- |
| 1 | [全球语言环境](/momentjs/momentjs_global_locale.htm)我们可以全局分配区域设置，所有日期/时间详细信息将在分配的区域设置中可用。 |
| 2 | [本地更改区域设置](/momentjs/momentjs_changing_locale_locally.htm)我们需要在本地应用区域设置，以防我们需要在应用程序中处理许多区域设置。 |
| 3 | [在浏览器中使用区域设置](/momentjs/momentjs_using_locale_in_browser.htm)我们可以通过将语言环境文件包含在脚本标记中来开始使用语言环境。 |
| 4 | [使用 Node.js 使用区域设置](/momentjs/momentjs_using_locale_using_nodejs.htm)如果您碰巧使用 Node.js ，那么当您执行 `npm install` 时，您将已经拥有语言环境文件。 |
| 5 | [momentjs_列出当前语言环境的日期/时间详细信息](/momentjs/momentjs_listing_datetime_details_of_current_locale.htm)您可以设置区域设置并检查月份、工作日等详细信息。 |
| 6 | [检查当前区域设置](/momentjs/momentjs_checking_current_locale.htm)我们可以使用 `moment.locale()` 检查当前区域设置。 |
| 7 | [访问特定于区域设置的功能](/momentjs/momentjs_accessing_locale_specific_functionality.htm)此处将看到当前加载的语言环境中可用的方法和属性。 |