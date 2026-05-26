# JavaScript - The Date Object

The Date object is a datatype built into the JavaScript language. Date objects are created with the `new Date()` as shown below.

Once a Date object is created, a number of methods allow you to operate on it. Most methods simply allow you to get and set the year, month, day, hour, minute, second, and millisecond fields of the object, using either local time or UTC (universal, or GMT) time.

The ECMAScript standard requires the Date object to be able to represent any date and time, to millisecond precision, within 100 million days before or after 1/1/1970. This is a range of plus or minus 273,785 years, so JavaScript can represent date and time till the year 275755.

## Syntax

You can use any of the following syntaxes to create a Date object using `Date()` constructor.

```
new Date( )
new Date(milliseconds)
new Date(datestring)
new Date(year,month,date[,hour,minute,second,millisecond ])
```

**Note** - Parameters in the brackets are always optional.

Here is a description of the parameters -

*   **No Argument** - With no arguments, the `Date()` constructor creates a Date object set to the current date and time.
*   **milliseconds** - When one numeric argument is passed, it is taken as the internal numeric representation of the date in milliseconds, as returned by the `getTime()` method. For example, passing the argument 5000 creates a date that represents five seconds past midnight on 1/1/70.
*   **datestring** - When one string argument is passed, it is a string representation of a date, in the format accepted by the `Date.parse()` method.
*   **7 agruments** - To use the last form of the constructor shown above. Here is a description of each argument -
    *   **year** - Integer value representing the year. For compatibility (in order to avoid the Y2K problem), you should always specify the year in full; use 1998, rather than 98.
    *   **month** - Integer value representing the month, beginning with 0 for January to 11 for December.
    *   **date** - Integer value representing the day of the month.
    *   **hour** - Integer value representing the hour of the day (24-hour scale).
    *   **minute** - Integer value representing the minute segment of a time reading.
    *   **second** - Integer value representing the second segment of a time reading.
    *   **millisecond** - Integer value representing the millisecond segment of a time reading.

## Date Properties

Here is a list of the properties of the Date object along with their description.

| Sr.No. | Property & Description |
| :--- | :--- |
| 1 | [`constructor`](/javascript/date_constructor.htm) Specifies the function that creates an object's prototype. |
| 2 | [`prototype`](/javascript/object_prototype.htm) The prototype property allows you to add properties and methods to an object |

In the following sections, we will have a few examples to demonstrate the usage of different Date properties.

## Date Methods

Here is a list of the methods used with `Date` and their description.

# Date Instance Methods

| Sr.No. | Method & Description |
| --- | --- |
| 1 | [`Date()`](/javascript/date_date.htm) Returns today's date and time |
| 2 | [`getDate()`](/javascript/date_getdate.htm) Returns the day of the month for the specified date according to local time. |
| 3 | [`getDay()`](/javascript/date_getday.htm) Returns the day of the week for the specified date according to local time. |
| 4 | [`getFullYear()`](/javascript/date_getfullyear.htm) Returns the year of the specified date according to local time. |
| 5 | [`getHours()`](/javascript/date_gethours.htm) Returns the hour in the specified date according to local time. |
| 6 | [`getMilliseconds()`](/javascript/date_getmilliseconds.htm) Returns the milliseconds in the specified date according to local time. |
| 7 | [`getMinutes()`](/javascript/date_getminutes.htm) Returns the minutes in the specified date according to local time. |
| 8 | [`getMonth()`](/javascript/date_getmonth.htm) Returns the month in the specified date according to local time. |
| 9 | [`getSeconds()`](/javascript/date_getseconds.htm) Returns the seconds in the specified date according to local time. |
| 10 | [`getTime()`](/javascript/date_gettime.htm) Returns the numeric value of the specified date as the number of milliseconds since January 1, 1970, 00:00:00 UTC. |
| 11 | [`getTimezoneOffset()`](/javascript/date_gettimezoneoffset.htm) Returns the time-zone offset in minutes for the current locale. |
| 12 | [`getUTCDate()`](/javascript/date_getutcdate.htm) Returns the day (date) of the month in the specified date according to universal time. |
| 13 | [`getUTCDay()`](/javascript/date_getutcday.htm) Returns the day of the week in the specified date according to universal time. |
| 14 | [`getUTCFullYear()`](/javascript/date_getutcfullyear.htm) Returns the year in the specified date according to universal time. |
| 15 | [`getUTCHours()`](/javascript/date_getutchours.htm) Returns the hours in the specified date according to universal time. |
| 16 | [`getUTCMilliseconds()`](/javascript/date_getutcmilliseconds.htm) Returns the milliseconds in the specified date according to universal time. |
| 17 | [`getUTCMinutes()`](/javascript/date_getutcminutes.htm) Returns the minutes in the specified date according to universal time. |
| 18 | [`getUTCMonth()`](/javascript/date_getutcmonth.htm) Returns the month in the specified date according to universal time. |
| 19 | [`getUTCSeconds()`](/javascript/date_getutcseconds.htm) Returns the seconds in the specified date according to universal time. |
| 20 | [`getYear()`](/javascript/date_getyear.htm) `Deprecated` - Returns the year in the specified date according to local time. Use `getFullYear` instead. |
| 21 | [`setDate()`](/javascript/date_setdate.htm) Sets the day of the month for a specified date according to local time. |
| 22 | [`setFullYear()`](/javascript/date_setfullyear.htm) Sets the full year for a specified date according to local time. |
| 23 | [`setHours()`](/javascript/date_sethours.htm) Sets the hours for a specified date according to local time. |
| 24 | [`setMilliseconds()`](/javascript/date_setmilliseconds.htm) Sets the milliseconds in the specified date according to local time. |
| 25 | [`setMinutes()`](/javascript/date_setminutes.htm) Sets the minutes in the specified date according to local time. |
| 26 | [`setMonth()`](/javascript/date_setmonth.htm) Sets the month for a specified date according to local time. |
| 27 | [`setSeconds()`](/javascript/date_setseconds.htm) Sets the seconds in the specified date according to local time. |
| 28 | [`setTime()`](/javascript/date_settime.htm) Sets the Date object to the time represented by a number of milliseconds since January 1, 1970, 00:00:00 UTC. |
| 29 | [`setUTCDate()`](/javascript/date_setutcdate.htm) Sets the day of the month for a specified date according to universal time. |
| 30 | [`setUTCFullYear()`](/javascript/date_setutcfullyear.htm) Sets the full year for a specified date according to universal time. |
| 31 | [`setUTCHours()`](/javascript/date_setutchours.htm) Sets the hour for a specified date according to universal time. |
| 32 | [`setUTCMilliseconds()`](/javascript/date_setutcmilliseconds.htm) Sets the milliseconds in the specified date according to universal time. |
| 33 | [`setUTCMinutes()`](/javascript/date_setutcminutes.htm) Sets the minutes in the specified date according to universal time. |
| 34 | [`setUTCMonth()`](/javascript/date_setutcmonth.htm) Sets the month for a specified date according to universal time. |
| 35 | [`setUTCSeconds()`](/javascript/date_setutcseconds.htm) Sets the seconds in the specified date according to universal time. |
| 36 | [`setYear()`](/javascript/date_setyear.htm) `Deprecated` - Sets the year for a specified date according to local time. Use `setFullYear` instead. |
| 37 | [`toDateString()`](/javascript/date_todatestring.htm) Returns the "date" portion of the Date as a human-readable string. |
| 38 | [`toGMTString()`](/javascript/date_togmtstring.htm) `Deprecated` - Converts a date to a string, using the Internet GMT conventions. Use `toUTCString` instead. |
| 39 | [`toLocaleDateString()`](/javascript/date_tolocaledatestring.htm) Returns the "date" portion of the Date as a string, using the current locale's conventions. |
| 40 | [`toLocaleFormat()`](/javascript/date_tolocaleformat.htm) Converts a date to a string, using a format string. |
| 41 | [`toLocaleString()`](/javascript/date_tolocalestring.htm) Converts a date to a string, using the current locale's conventions. |
| 42 | [`toLocaleTimeString()`](/javascript/date_tolocaletimestring.htm) Returns the "time" portion of the Date as a string, using the current locale's conventions. |
| 43 | [`toSource()`](/javascript/date_tosource.htm) Returns a string representing the source for an equivalent Date object; you can use this value to create a new object. |
| 44 | [`toString()`](/javascript/date_tostring.htm) Returns a string representing the specified Date object. |
| 45 | [`toTimeString()`](/javascript/date_totimestring.htm) Returns the "time" portion of the Date as a human-readable string. |
| 46 | [`toUTCString()`](/javascript/date_toutcstring.htm) Converts a date to a string, using the universal time convention. |
| 47 | [`valueOf()`](/javascript/date_valueof.htm) Returns the primitive value of a Date object. |

Converts a date to a string, using the universal time convention.

# Date Static Methods

In addition to the many instance methods listed previously, the Date object also defines two static methods. These methods are invoked through the `Date()` constructor itself.

| Sr.No. | Method & Description |
| --- | --- |
| 1 | [`Date.parse( )`](/javascript/date_parse.htm) Parses a string representation of a date and time and returns the internal millisecond representation of that date. |
| 2 | [`Date.UTC( )`](/javascript/date_utc.htm) Returns the millisecond representation of the specified UTC date and time. |

In the following sections, we will have a few examples to demonstrate the usages of Date Static methods.