# Run with mypy --strict to catch unused ignores if removed members reappear.
from typing import TYPE_CHECKING

from neispy import Neispy

if TYPE_CHECKING:
    from neispy.sync import SyncNeispy, SyncNeispyRequest

    SyncNeispyRequest(None, 1, 100, None)
    SyncNeispy(None, 1, 100, None)
    SyncNeispyRequest(None, 1, 100, None, Type="xml")  # type: ignore[call-arg]
    SyncNeispyRequest(None, 1, 100, None, only_rows=True)  # type: ignore[call-arg]
    SyncNeispy(Type="xml")  # type: ignore[call-arg]
    SyncNeispy(only_rows=True)  # type: ignore[call-arg]

    client = Neispy.sync()
    page: int = client.pIndex
    size: int = client.pSize
    client.Type  # type: ignore[attr-defined]
    client.only_rows  # type: ignore[attr-defined]
