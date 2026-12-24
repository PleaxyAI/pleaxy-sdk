from typing import Literal, cast

CommentMeetingViewProposedBy = Literal["buyer", "supplier"]

COMMENT_MEETING_VIEW_PROPOSED_BY_VALUES: set[CommentMeetingViewProposedBy] = {
    "buyer",
    "supplier",
}


def check_comment_meeting_view_proposed_by(value: str) -> CommentMeetingViewProposedBy:
    if value in COMMENT_MEETING_VIEW_PROPOSED_BY_VALUES:
        return cast(CommentMeetingViewProposedBy, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {COMMENT_MEETING_VIEW_PROPOSED_BY_VALUES!r}"
    )
