from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue
)


def build_metadata_filter(
    source=None,
    page=None
):

    conditions = []

    if source:
        conditions.append(
            FieldCondition(
                key="metadata.source",
                match=MatchValue(value=source)
            )
        )

    if page is not None:
        conditions.append(
            FieldCondition(
                key="metadata.page",
                match=MatchValue(value=page)
            )
        )

    if not conditions:
        return None

    return Filter(must=conditions)