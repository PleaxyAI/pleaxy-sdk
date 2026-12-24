from typing import Literal, cast

FocusExportSummaryStatus = Literal["ready"]

FOCUS_EXPORT_SUMMARY_STATUS_VALUES: set[FocusExportSummaryStatus] = {
    "ready",
}


def check_focus_export_summary_status(value: str) -> FocusExportSummaryStatus:
    if value in FOCUS_EXPORT_SUMMARY_STATUS_VALUES:
        return cast(FocusExportSummaryStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FOCUS_EXPORT_SUMMARY_STATUS_VALUES!r}"
    )
