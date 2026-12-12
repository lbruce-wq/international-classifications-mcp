from international_classifications_mcp.registry import (
    browse_hierarchy,
    export_choices,
    search_codes,
)


def test_all_units_reachable():
    codes = []
    cursor = 0
    while cursor is not None:
        page = export_choices("unece_rec20", cursor=cursor)
        assert page.truncated and "Partial export" in page.warning
        assert page.total == 2136
        codes.extend(row["name"] for row in page.rows)
        cursor = page.next_cursor
    assert len(codes) == len(set(codes)) == 2136
    assert codes == [
        row.code
        for i in range(0, 2200, 500)
        for row in browse_hierarchy("unece_rec20", limit=500, cursor=i)
    ]
    assert not browse_hierarchy("unece_rec20", cursor=2136)
    assert not export_choices("unece_rec20", limit=10000).truncated


def test_search_count_independent_of_page_size():
    first = search_codes("manager", limit=1)
    both = search_codes("manager", limit=2)
    second = search_codes("manager", limit=1, cursor=first.next_cursor)
    assert first.total == both.total == second.total > 2
    assert first.results + second.results == both.results
