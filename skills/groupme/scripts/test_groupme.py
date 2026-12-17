#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///
"""Offline tests for the groupme script: uv run --script test_groupme.py."""

import importlib.machinery
import importlib.util
import io
import json
import os
import sqlite3
import tempfile
import threading
import unittest
from contextlib import closing, redirect_stdout
from pathlib import Path
from unittest.mock import patch

LOADER = importlib.machinery.SourceFileLoader("groupme", str(Path(__file__).with_name("groupme")))
SPEC = importlib.util.spec_from_loader("groupme", LOADER)
gm = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(gm)


def msg(i, text, name="Sam", ts=None):
    return {
        "id": str(i),
        "created_at": ts if ts is not None else 1_700_000_000 + i,
        "name": name,
        "text": text,
        "attachments": [],
        "favorited_by": [],
    }


class FakeAPI:
    """Serves newest-first pages like GroupMe; None (HTTP 304) once history is exhausted."""

    def __init__(self, messages, key="messages", page=2):
        self.messages = sorted(messages, key=lambda m: int(m["id"]), reverse=True)
        self.key, self.page, self.calls = key, page, []

    def __call__(self, path, params):
        self.calls.append((path, dict(params)))
        rows = self.messages
        if params.get("before_id"):
            rows = [m for m in rows if int(m["id"]) < int(params["before_id"])]
        if params.get("after_id"):
            rows = sorted((m for m in rows if int(m["id"]) > int(params["after_id"])), key=lambda m: int(m["id"]))
        rows = rows[: min(self.page, int(params.get("limit", 20)))]
        return {"count": len(self.messages), self.key: rows} if rows else None


class Isolated(unittest.TestCase):
    """Each test gets its own archive file, so no test sees another's cache."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = patch.dict(os.environ, {"GROUPME_ARCHIVE": os.path.join(self.tmp.name, "archive.sqlite")})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.tmp.cleanup()


def run(argv, api):
    out = io.StringIO()
    with patch.object(gm, "get", api), redirect_stdout(out):
        gm.main(argv)
    return [json.loads(line) for line in out.getvalue().splitlines()]


class SearchTests(Isolated):
    def test_pages_back_through_all_history_case_insensitive(self):
        api = FakeAPI([msg(1, "Refund for dues"), msg(2, "hi"), msg(3, "no REFUND yet"), msg(4, "ok"), msg(5, "x")])
        hits = run(["search", "123", "refund"], api)
        self.assertEqual([h["id"] for h in hits], ["3", "1"])
        self.assertEqual(api.calls[0][0], "/groups/123/messages")
        self.assertEqual([c[1].get("before_id") for c in api.calls], [None, "4", "2", "1"])

    def test_since_filters_results(self):
        api = FakeAPI([msg(i, "refund") for i in range(1, 9)])
        since = gm.iso(1_700_000_000 + 6)[:19]
        hits = run(["search", "123", "refund", "--since", since], api)
        self.assertEqual([h["id"] for h in hits], ["8", "7", "6"])

    def test_dm_uses_direct_messages(self):
        api = FakeAPI([msg(1, "refund?"), msg(2, "nope")], key="direct_messages")
        hits = run(["search", "dm:42", "refund"], api)
        self.assertEqual([h["id"] for h in hits], ["1"])
        self.assertEqual(api.calls[0], ("/direct_messages", {"other_user_id": "42"}))

    def test_message_shape(self):
        m = msg(7, "see pic", name="Pat", ts=0)
        m["attachments"] = [{"type": "image", "url": "https://i.groupme.com/x"}]
        m["favorited_by"] = ["1", "2"]
        (hit,) = run(["search", "1", "pic"], FakeAPI([m]))
        self.assertEqual(
            hit,
            {
                "id": "7",
                "at": "1970-01-01T00:00:00Z",
                "name": "Pat",
                "text": "see pic",
                "likes": 2,
                "attachments": ["image https://i.groupme.com/x"],
            },
        )


class HistoryTests(Isolated):
    def test_before_and_after_windows(self):
        api = FakeAPI([msg(i, f"m{i}") for i in range(1, 11)], page=2)
        self.assertEqual(
            [h["id"] for h in run(["history", "9", "--before-id", "6", "--limit", "3"], api)], ["5", "4", "3"]
        )
        self.assertEqual(
            [h["id"] for h in run(["history", "9", "--after-id", "6", "--limit", "3"], api)], ["7", "8", "9"]
        )

    def test_latest_by_default(self):
        api = FakeAPI([msg(i, f"m{i}") for i in range(1, 6)], page=100)
        self.assertEqual([h["id"] for h in run(["history", "9", "--limit", "2"], api)], ["5", "4"])


class ListTests(Isolated):
    def test_groups_include_former(self):
        pages = {
            "/groups": [[{"id": "1", "name": "EC", "messages": {"count": 9, "last_message_created_at": 0}}], []],
            "/groups/former": [[{"id": "2", "name": "Old", "messages": {"count": 3, "last_message_created_at": 0}}]],
        }

        def api(path, params):
            rows = pages[path]
            p = int(params.get("page", 1)) - 1
            return rows[p] if p < len(rows) else []

        rows = run(["groups"], api)
        self.assertEqual(
            [(r["id"], r["name"], r["former"], r["messages"]) for r in rows],
            [("1", "EC", False, 9), ("2", "Old", True, 3)],
        )


class Router:
    """Routes /groups listings and per-group message paths to fakes; a group id mapped to an int raises that HTTP code."""

    def __init__(self, groups, messages):
        self.groups, self.messages, self.calls = groups, messages, []

    def __call__(self, path, params):
        self.calls.append(path)
        if path == "/groups":
            return self.groups if int(params.get("page", 1)) == 1 else []
        if path == "/groups/former":
            return []
        gid = path.split("/")[2]
        api = self.messages[gid]
        if isinstance(api, int):
            raise gm.ApiError(api, path, "")
        return api(path, params)


def group(i, name):
    return {"id": i, "name": name, "messages": {"count": 1, "last_message_created_at": 0}}


class FilterAndScopeTests(Isolated):
    def test_sender_filter_with_empty_pattern(self):
        api = FakeAPI([msg(1, "a", name="Pat Lee"), msg(2, "b", name="Sam"), msg(3, "c", name="pat q")])
        self.assertEqual([h["id"] for h in run(["search", "1", "", "--from", "PAT"], api)], ["3", "1"])

    def test_group_resolved_by_name(self):
        r = Router([group("7", "Board Room 2023"), group("8", "Planning")], {"7": FakeAPI([msg(1, "refund")])})
        self.assertEqual([h["id"] for h in run(["search", "BOARD ROOM", "refund"], r)], ["1"])
        self.assertIn("/groups/7/messages", r.calls)

    def test_ambiguous_name_exits(self):
        r = Router([group("7", "EC Fall"), group("8", "EC Spring")], {})
        with self.assertRaises(SystemExit):
            run(["search", "ec", "x"], r)

    def test_search_all_tags_group_and_survives_errors(self):
        r = Router(
            [group("7", "One"), group("8", "Gone"), group("9", "Two")],
            {"7": FakeAPI([msg(1, "refund"), msg(2, "no")]), "8": 404, "9": FakeAPI([msg(5, "Refund!")])},
        )
        hits = run(["search", "all", "refund"], r)
        self.assertEqual(sorted((h["group"], h["id"]) for h in hits), [("One", "1"), ("Two", "5")])

    def test_left_group_404_explains(self):
        self.assertIn("left", str(gm.ApiError(404, "/groups/1/messages", "")))


class ArchiveTests(Isolated):
    def test_all_commands_initialize_archive_before_parallel_workers(self):
        for command in (["sync", "all"], ["search", "all", "match"]):
            with self.subTest(command=command), tempfile.TemporaryDirectory() as tmp:
                path = os.path.join(tmp, "archive.sqlite")
                start = threading.Barrier(6)
                fetch = threading.Barrier(6)
                real_archive = gm.archive

                def archive(start=start, path=path, real_archive=real_archive):
                    if threading.current_thread() is not threading.main_thread():
                        start.wait(timeout=5)
                        self.assertTrue(os.path.exists(path), "workers started before archive initialization")
                        with closing(sqlite3.connect(f"file:{path}?mode=rw", uri=True)) as db:
                            self.assertEqual(db.execute("PRAGMA journal_mode").fetchone()[0], "wal")
                            db.execute("SELECT conv FROM backfill")
                    return real_archive()

                router = Router(
                    [group(str(i), f"Group {i}") for i in range(6)],
                    {str(i): FakeAPI([msg(i, "match")]) for i in range(6)},
                )

                def api(endpoint, params, fetch=fetch, router=router):
                    if endpoint.endswith("/messages") and "before_id" not in params:
                        fetch.wait(timeout=5)  # Fetches must remain concurrent after initialization.
                    return router(endpoint, params)

                with patch.dict(os.environ, {"GROUPME_ARCHIVE": path}), patch.object(gm, "archive", archive):
                    hits = run(command, api)
                with closing(sqlite3.connect(path)) as db:
                    self.assertEqual(db.execute("SELECT count(*) FROM messages").fetchone()[0], 6)
                    self.assertEqual(db.execute("SELECT sum(complete) FROM backfill").fetchone()[0], 6)
                if command[0] == "search":
                    self.assertEqual({h["id"] for h in hits}, {str(i) for i in range(6)})

    def test_second_search_reads_the_archive(self):
        api = FakeAPI([msg(i, "refund" if i % 2 else "x") for i in range(1, 8)])
        first = run(["search", "123", "refund"], api)
        calls = len(api.calls)
        second = run(["search", "123", "refund"], api)
        self.assertEqual(first, second)
        self.assertEqual(len(api.calls) - calls, 1)  # one head page, already known

    def test_new_messages_and_likes_are_picked_up(self):
        api = FakeAPI([msg(i, "refund") for i in range(1, 6)])
        run(["search", "123", "refund"], api)
        api.messages[0]["favorited_by"] = ["a", "b"]
        api.messages.insert(0, msg(6, "late refund"))
        hits = run(["search", "123", "refund"], api)
        self.assertEqual([h["id"] for h in hits][:2], ["6", "5"])
        self.assertEqual(hits[1]["likes"], 2)

    def test_interrupted_backfill_resumes(self):
        api = FakeAPI([msg(i, "refund") for i in range(1, 10)])
        real, n = api.__call__, {"calls": 0}

        def flaky(path, params):
            n["calls"] += 1
            if n["calls"] == 3:
                raise gm.ApiError(500, path, "")
            return real(path, params)

        with self.assertRaises(SystemExit):
            run(["search", "123", "refund"], flaky)
        first = len(api.calls)
        hits = run(["search", "123", "refund"], api)
        self.assertEqual([h["id"] for h in hits], [str(i) for i in range(9, 0, -1)])
        self.assertEqual([c[1].get("before_id") for c in api.calls[first:]], [None, "6", "4", "2", "1"])  # resume at 6

    def test_archive_is_owner_only(self):
        run(["search", "123", "x"], FakeAPI([msg(1, "x")]))
        self.assertEqual(os.stat(os.environ["GROUPME_ARCHIVE"]).st_mode & 0o777, 0o600)

    def test_sync_all_skips_left_groups(self):
        r = Router([group("7", "One"), group("8", "Gone")], {"7": FakeAPI([msg(1, "a")]), "8": 404})
        run(["sync", "all"], r)
        hits = run(["search", "7", "a"], Router([], {"7": FakeAPI([msg(1, "a")])}))
        self.assertEqual([h["id"] for h in hits], ["1"])


if __name__ == "__main__":
    unittest.main()
