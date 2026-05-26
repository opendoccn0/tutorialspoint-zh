# ES6 - Date

The `Date` object is a datatype built into the JavaScript language. Date objects are created with the new `Date()` as shown in the following syntax.

Once a `Date` object is created, a number of methods allow you to operate on it. Most methods simply allow you to get and set the year, month, day, hour, minute, second, and millisecond fields of the object, using either local time or UTC (universal, or GMT) time.

The ECMAScript standard requires the `Date` object to be able to represent any date and time, to millisecond precision, within 100 million days before or after 1/1/1970. This is a range of plus or minus 273,785 years, so JavaScript can represent date and time till the year 275755.

You can use any of the following syntax to create a `Date` object using the `Date()` constructor.

```
new Date() 
new Date(milliseconds) 
new Date(datestring) 
new Date(year, month, date[, hour, minute, second, millisecond])
```

**Note** − Parameters in the brackets are always optional.

## Date Properties

Here is a list of the properties of the `Date` object along with their description.

| Sr.No | Property & Description |
| :--- | :--- |
| 1 | [`constructor`](/es6/es6_date_property_constructor.htm) - Specifies the function that creates an object's prototype |
| 2 | [`prototype`](/es6/es6_date_property_prototype.htm) - The prototype property allows you to add properties and methods to an object |

## Date Methods

Following is a list of different date methods along with the description.

| Sr.No | Method & Description |
| :--- | :--- |
| 1 | [`Date()`](/es6/es6_date_method.htm) - Returns today's date and time |
| 2 | [`getDate()`](/es6/es6_getdate_method.htm) - Returns the day of the month for the specified date according to the local time |
| 3 | [`getDay()`](/es6/es6_getday_method.htm) - Returns the day of the week for the specified date according to the local time |
| 4 | [`getFullYear()`](/es6/es6_getfullyear_method.htm) - Returns the year of the specified date according to the local time |
| 5 | [`getHours()`](/es6/es6_gethours_method.htm) - Returns the hour in the specified date according to the local time |
| 6 | [`getMilliseconds()`](/es6/es6_getmilliseconds_method.htm) - Returns the milliseconds in the specified date according to the local time |
| 7 | [`getMinutes()`](/es6/es6_getminutes_method.htm) - Returns the minutes in the specified date according to the local time |
| 8 | [`getMonth()`](/es6/es6_getmonth_method.htm) - Returns the month in the specified date according to the local time |
| 9 | [`getSeconds()`](/es6/es6_getseconds_method.htm) - Returns the seconds in the specified date according to the local time |
| 10 | [`getTime()`](/es6/es6_gettime_method.htm) - Returns the numeric value of the specified date as the number of milliseconds since January 1, 1970, 00:00:00 UTC |
| 11 | [`getTimezoneOffset()`](/es6/es6_gettimezoneoffset_method.htm) - Returns the time-zone offset in minutes for the current locale |
| 12 | [`getUTCDate()`](/es6/es6_getutcdate_method.htm) - Returns the day (date) of the month in the specified date according to the universal time |
| 13 | [`getUTCDay()`](/es6/es6_getutcday_method.htm) - Returns the day of the week in the specified date according to the universal time |
| 14 | [`getUTCFullYear()`](/es6/es6_getutcfullyear_method.htm) - Returns the year in the specified date according to the universal time |
| 15 | [`getUTCHours()`](/es6/es6_getutchours_method.htm) - Returns the hours in the specified date according to the universal time |
| 16 | [`getUTCMilliseconds()`](/es6/es6_getutcmilliseconds_method.htm) - Returns the milliseconds in the specified date according to the universal time |
| 17 | [`getUTCMinutes()`](/es6/es6_getutcminutes_method.htm) - Returns the minutes in the specified date according to the universal time |
| 18 | [`getUTCMonth()`](/es6/es6_getutcmonth_method.htm) - Returns the month in the specified date according to the universal time |
| 19 | [`getUTCSeconds()`](/es6/es6_getutcseconds_method.htm) - Returns the seconds in the specified date according to the universal time |
| 20 | [`setDate()`](/es6/es6_setdate_method.htm) - Sets the day of the month for a specified date according to the local time |
| 21 | [`setFullYear()`](/es6/es6_setfullyear_method.htm) - Sets the full year for a specified date according to the local time |
| 22 | [`setHours()`](/es6/es6_sethours_method.htm) - Sets the hours for a specified date according to the local time |
| 23 | [`setMilliseconds()`](/es6/es6_setmilliseconds_method.htm) - Sets the milliseconds for a specified date according to the local time |
| 24 | [`setMinutes()`](/es6/es6_setminutes_method.htm) - Sets the minutes for a specified date according to the local time |
| 25 | [`setMonth()`](/es6/es6_setmonth_method.htm) - Sets the month for a specified date according to the local time |
| 26 | [`setSeconds()`](/es6/es6_setseconds_method.htm) - Sets the seconds for a specified date according to the local time |
| 27 | [`setTime()`](/es6/es6_settime_method.htm) - Sets the `Date` object to the time represented by a number of milliseconds since January 1, 1970, 00:00:00 UTC |
| 28 | [`setUTCDate()`](/es6/es6_setutcdate_method.htm) - Sets the `Date` object to the time represented by a number of milliseconds since January 1, 1970, 00:00:00 UTC |
| 29 | [`setUTCFullYear()`](/es6/es6_setutcfullyear_method.htm) - Sets the full year for a specified date according to the universal time |
| 30 | [`setUTCHours()`](/es6/es6_setutchours_method.htm) - Sets the hour for a specified date according to the universal time |
| 31 | [`setUTCMilliseconds()`](/es6/es6_setutcmilliseconds_method.htm) - Sets the milliseconds for a specified date according to the universal time |
| 32 | [`setUTCMinutes()`](/es6/es6_setutcminutes_method.htm) - Sets the minutes for a specified date according to the universal time |
| 33 | [`setUTCMonth()`](/es6/es6_setutcmonth_method.htm) - Sets the month for a specified date according to the universal time |
| 34 | [`setUTCSeconds()`](/es6/es6_setutcseconds_method.htm) - Sets the seconds for a specified date according to the universal time |
| 35 | [`toDateString()`](/es6/es6_todatestring_method.htm) - Returns the "date" portion of the `Date` as a human-readable string |
| 36 | [`toLocaleDateString()`](/es6/es6_tolocaledatestring_method.htm) - Returns the "date" portion of the `Date` as a string, using the current locale's conventions |
| 37 | [`toLocaleString()`](/es6/es6_tolocalestring_method.htm) - Converts a date to a string, using the current locale's conventions |
| 38 | [`toLocaleTimeString()`](/es6/es6_tolocaletimestring_method.htm) - Returns the "time" portion of the `Date` as a string, using the current locale's conventions |
| 39 | [`toString()`](/es6/es6_tostring_method.htm) - Returns a string representing the specified `Date` object |
| 40 | [`toTimeString()`](/es6/es6_totimestring_method.htm) - Returns the "time" portion of the `Date` as a human-readable string |
| 41 | [`toUTCString()`](/es6/es6_toutcstring_method.htm) - Converts a date to a string, using the universal time convention |
| 42 | [`valueOf()`](/es6/es6_valueof_method.htm) - Returns the primitive value of a `Date` object |