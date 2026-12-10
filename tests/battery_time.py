"""Date and time search queries, written as a student would type them (not copied from the entry tags).
Run: python3 tests/battery_time.py $PWD/index.html  [-v]"""
import sys
from playwright.sync_api import sync_playwright

Q = [
# ---- types and formats
("what is the difference between timestamp and datetime", ["time-types"]),
("what does NaT mean", ["time-types", "time-parse"]),
("what is datetime64[ns]", ["time-types"]),
("what does %Y %m %d mean", ["time-format-codes"]),
("what is %b and %B in a date format", ["time-format-codes"]),
("date format with month name like March 4, 2025", ["time-format-codes", "time-parse-formats"]),
("12 hour clock AM PM format", ["time-format-codes"]),
("date format string for 04/03/2025", ["time-format-codes", "time-parse", "dtm-format-cookbook"]),
("my dates are in different formats", ["time-parse-formats"]),
("03/04/2025 is that march or april", ["time-parse-formats"]),
("dayfirst", ["time-parse-formats", "time-parse"]),
("find which dates failed to convert", ["time-parse-formats"]),
("errors coerce date", ["time-parse-formats", "time-parse"]),
("date and time in separate columns combine", ["time-parse-formats"]),
("convert unix timestamp to date", ["time-epoch"]),
("seconds since 1970 to datetime", ["time-epoch", "err-datetime-1970"]),
("milliseconds timestamp to date", ["time-epoch"]),
("year month and day are in separate columns", ["time-from-columns"]),
("make a date from year and month columns", ["time-from-columns"]),
("convert year column to datetime", ["time-from-columns", "err-datetime-1970"]),
# ---- parts, text, rounding
("get the week number from a date", ["time-dt-all"]),
("is the date the end of the month", ["time-dt-all"]),
("quarter of the year from date", ["time-dt-all", "time-dt-parts", "time-period-dtype"]),
("how many days in the month", ["time-dt-all"]),
("is leap year", ["time-dt-all"]),
("day of week as a number monday 0", ["time-dt-all", "time-dt-parts", "time-business-days"]),
("convert date to string", ["time-strftime"]),
("year-month label from date", ["time-strftime", "time-period-dtype"]),
("months sorted alphabetically instead of in order", ["time-strftime", "time-groupby-periods"]),
("put the date in a filename", ["time-strftime"]),
("remove the time from a datetime", ["time-floor-round"]),
("round timestamps to the nearest hour", ["time-floor-round"]),
("first day of the month for each date", ["time-floor-round", "time-period-dtype"]),
("round to 15 minutes", ["time-floor-round"]),
# ---- arithmetic
("number of days between two dates", ["time-between-dates", "time-timedelta"]),
("calculate age in years from date of birth", ["time-timedelta"]),
("total_years attribute error", ["time-timedelta"]),
("convert timedelta to hours", ["time-timedelta", "dur-units"]),
("add one month to a date", ["time-offsets"]),
("add 3 months to every date in a column", ["time-offsets"]),
("last day of the month", ["time-offsets", "time-floor-round"]),
("next business day", ["time-offsets", "time-business-days"]),
("count working days between two dates", ["time-business-days"]),
("flag weekends", ["time-business-days"]),
("generate a list of dates between two dates", ["time-date-range"]),
("every day in 2025", ["time-date-range"]),
("create a calendar table", ["time-date-range"]),
("convert utc to local time", ["time-timezone"]),
("tz-naive and tz-aware error", ["time-timezone"]),
("daylight saving", ["time-timezone"]),
# ---- selecting
("sales in the last 30 days", ["time-last-n-days"]),
("year to date", ["time-last-n-days", "time-cumulative"]),
("compare this month with last month", ["time-last-n-days", "time-shift-diff"]),
("rows between two dates", ["time-select-dates", "filter-between"]),
("compare before and after a date", ["time-before-after"]),
("orders between 5pm and 9pm", ["time-select-time-of-day"]),
("lunchtime versus dinner orders", ["time-select-time-of-day"]),
("filter by hour of the day", ["time-select-time-of-day"]),
# ---- grouping
("total sales per weekday", ["time-groupby-periods", "time-weekday"]),
("average per month of the year", ["time-groupby-periods"]),
("group by quarter", ["time-groupby-periods", "time-period-dtype"]),
("sales by week", ["time-groupby-periods", "time-resample-options", "time-resample"]),
("is there a seasonal pattern", ["time-seasonal-profile", "time-describe", "time-decompose"]),
("which month is above average", ["time-seasonal-profile"]),
("busiest hour of the day", ["time-hour-weekday"]),
("heatmap of hour and weekday", ["time-hour-weekday"]),
("when do orders happen", ["time-hour-weekday", "time-select-time-of-day"]),
("pivot table with months as rows", ["time-pivot-wide"]),
("long to wide format for time series", ["time-pivot-wide"]),
# ---- resample
("monthly summary table with count sum and average", ["time-resample-aggs", "time-case-monthly-report"]),
("open high low close", ["time-resample-aggs"]),
("weeks starting on monday", ["time-resample-options", "time-groupby-periods"]),
("resample every 15 minutes", ["time-resample-options"]),
("fiscal quarter", ["time-resample-options", "time-period-dtype"]),
("closed and label in resample", ["time-resample-options"]),
("convert monthly data to daily", ["time-upsample"]),
("interpolate missing dates", ["time-upsample", "ts-missing-dates"]),
("forward fill time series", ["time-upsample", "missing-ffill"]),
("are my dates sorted and unique", ["time-find-gaps"]),
("largest gap between dates", ["time-find-gaps"]),
("which days are missing from my data", ["time-find-gaps", "ts-missing-dates", "time-date-range"]),
# ---- cumulative / rolling
("running total", ["time-cumulative", "stats-percent-cumulative"]),
("cumulative sum over time", ["time-cumulative", "stats-percent-cumulative"]),
("expanding mean", ["time-cumulative"]),
("7 day moving average", ["time-rolling-options", "time-rolling"]),
("rolling window by days not rows", ["time-rolling-options"]),
("exponentially weighted moving average", ["time-rolling-options"]),
("rolling average inside each group", ["time-rolling-options"]),
("centered moving average", ["time-rolling-options"]),
# ---- analysis
("detect unusual days", ["time-spikes"]),
("z score anomaly in time series", ["time-spikes"]),
("compound annual growth rate", ["time-growth"]),
("index a series to 100", ["time-growth", "time-compare-two"]),
("separate trend and seasonality", ["time-decompose"]),
("seasonal_decompose", ["time-decompose"]),
("autocorrelation", ["time-autocorr"]),
("is my series correlated with its past", ["time-autocorr"]),
("days since last purchase", ["time-first-last"]),
("first and last date for each group", ["time-first-last"]),
# ---- prediction
("create lag features", ["time-lag-features"]),
("data leakage rolling feature", ["time-lag-features", "model-leakage"]),
("train test split for time series", ["time-train-test-split"]),
("TimeSeriesSplit", ["time-train-test-split"]),
("use month as a feature in regression", ["time-date-features"]),
("sine cosine encoding of month", ["time-date-features"]),
("forecast next three months", ["time-forecast-basic"]),
("naive forecast baseline", ["time-forecast-basic", "model-baseline"]),
# ---- plotting
("x axis dates overlap", ["time-plot-dates", "plot-fixes"]),
("format dates on the x axis", ["time-plot-dates"]),
("show month names on the axis", ["time-plot-dates"]),
("draw a vertical line at a date", ["time-plot-events", "plot-annotate"]),
("shade a period on a plot", ["time-plot-events"]),
("compare years on the same chart", ["time-plot-years"]),
# ---- cases and index
("monthly sales report", ["time-case-monthly-report"]),
("when are deliveries late", ["time-case-delivery"]),
("maximum drawdown", ["time-case-stock"]),
("stock volatility", ["time-case-stock", "time-stock-returns"]),
("all the datetime functions", ["time-recipes-index", "time-dt-all", "dtm-cheatsheet"]),
("date cheat sheet", ["time-recipes-index", "dtm-cheatsheet"]),
]

if __name__ == "__main__":
    path = sys.argv[1]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + path); pg.wait_for_timeout(500)
        hits1 = hits3 = hits10 = 0; miss = []
        for q, ok in Q:
            res = pg.evaluate("q => window.__search(q).list.slice(0,10).map(r => r.e.id)", q)
            r = next((i for i, x in enumerate(res) if x in ok), None)
            if r == 0: hits1 += 1
            if r is not None and r < 3: hits3 += 1
            if r is not None: hits10 += 1
            if r is None or r >= 3:
                miss.append((q, ok, res[:5], r))
        n = len(Q)
        print(f"queries {n}  top1 {hits1} ({hits1/n:.0%})  top3 {hits3} ({hits3/n:.0%})  top10 {hits10} ({hits10/n:.0%})  js-errors {errs}")
        for m in miss:
            print("MISS", m[0], "| want", m[1], "| got", m[2], "| rank", m[3])
        b.close()
