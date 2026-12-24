from typing import Literal, cast

FocusExportVersion = Literal["1.2", "1.4", "1.5"]

FOCUS_EXPORT_VERSION_VALUES: set[FocusExportVersion] = {
    "1.2",
    "1.4",
    "1.5",
}


def check_focus_export_version(value: str) -> FocusExportVersion:
    if value in FOCUS_EXPORT_VERSION_VALUES:
        return cast(FocusExportVersion, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FOCUS_EXPORT_VERSION_VALUES!r}"
    )
