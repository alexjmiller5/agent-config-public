#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = ["numpy", "pillow", "pillow-heif"]
# ///
"""Offline tests for message-media against a made-up Messages store and Photos library."""
# test-requires: ffmpeg

import importlib.machinery
import importlib.util
import json
import sqlite3
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np
from PIL import Image

LOADER = importlib.machinery.SourceFileLoader("message_media", str(Path(__file__).with_name("message-media")))
SPEC = importlib.util.spec_from_loader("message_media", LOADER)
mm = importlib.util.module_from_spec(SPEC)
sys.modules["message_media"] = mm  # the worker processes look functions up by module name
LOADER.exec_module(mm)

UUIDS = {n: f"{n:08d}-0000-0000-0000-000000000000" for n in range(1, 4)}


def picture(seed, size=(640, 480)):
    noise = np.random.default_rng(seed).integers(0, 255, (6, 8, 3), dtype=np.uint8)
    return Image.fromarray(noise).resize(size, Image.BICUBIC)


class MessageMedia(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.messages, self.library, self.out = (self.root / n for n in ("Messages", "Photos", "out"))
        (self.messages / "Attachments").mkdir(parents=True)
        self.db = sqlite3.connect(self.messages / "chat.db")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE attachment (guid, filename, transfer_name, mime_type, is_sticker);
            CREATE TABLE message (date, is_from_me, handle_id);
            CREATE TABLE handle (id);
            CREATE TABLE chat (display_name);
            CREATE TABLE message_attachment_join (message_id, attachment_id);
            CREATE TABLE chat_message_join (chat_id, message_id);
            CREATE TABLE chat_handle_join (chat_id, handle_id);
            INSERT INTO handle VALUES ('+15550100');
            INSERT INTO chat VALUES ('Trip');
            INSERT INTO chat_handle_join VALUES (1, 1);
        """)
        thumbs = self.library / "resources/derivatives/masters/0"
        thumbs.mkdir(parents=True)
        (self.library / "database").mkdir()
        with sqlite3.connect(self.library / "database/Photos.sqlite") as db:
            db.executescript("""
                CREATE TABLE ZASSET (Z_PK INTEGER PRIMARY KEY, ZUUID, ZKIND, ZDURATION, ZTRASHEDSTATE, ZSAVEDASSETTYPE,
                                     ZWIDTH, ZHEIGHT, ZADDEDDATE);
                CREATE TABLE ZADDITIONALASSETATTRIBUTES (ZASSET, ZORIGINALFILESIZE, ZORIGINALFILENAME);
            """)
            for n, trashed, kind in ((1, 0, 6), (2, 1, 6), (3, 0, 4)):
                db.execute("INSERT INTO ZASSET VALUES (?, ?, 0, 0, ?, ?, 640, 480, 0)", (n, UUIDS[n], trashed, kind))
                picture(n).resize((160, 120)).save(thumbs / f"{UUIDS[n]}_4_5005_c.jpeg")
        db.close()

    def attach(self, name, image=None, mime="image/jpeg", date=500_000_000, mine=0, sticker=0, **save):
        """The recorded path belongs to another Mac, as in a backup."""
        if image:
            image.save(self.messages / "Attachments" / name, **save)
        a = self.db.execute(
            "INSERT INTO attachment VALUES (?, ?, ?, ?, ?)",
            (f"guid-{name}", f"/Users/someone/Library/Messages/Attachments/{name}", name, mime, sticker),
        ).lastrowid
        m = self.db.execute("INSERT INTO message VALUES (?, ?, 1)", (date, mine)).lastrowid
        self.db.execute("INSERT INTO message_attachment_join VALUES (?, ?)", (m, a))
        self.db.execute("INSERT INTO chat_message_join VALUES (1, ?)", (m,))
        self.db.commit()

    def run_main(self, *argv):
        with patch.object(sys, "argv", ["message-media", *map(str, argv)]), patch("builtins.print"):
            mm.main()

    def scan(self, *extra):
        self.run_main("scan", "--messages", self.messages, "--library", self.library, "--out", self.out, *extra)
        return {e["name"]: e for e in json.loads((self.out / "manifest.json").read_text())}

    def test_status_of_every_kind_of_attachment(self):
        exif = Image.Exif()
        exif[0x0110] = "Phone 5"
        self.attach("in-library.jpg", picture(1, (320, 240)), quality=60)
        self.attach("trashed.jpg", picture(2))
        self.attach("shared.jpg", picture(3))
        self.attach("camera.jpg", picture(10), exif=exif)
        self.attach("camera-small.jpg", picture(10, (320, 240)))
        self.attach("untagged.jpg", picture(13, (960, 1280)))
        self.attach("meme.png", picture(11), mime="image/png")
        self.attach("sticker.png", picture(12), mime="image/png", sticker=1)
        self.attach("gone.jpg")
        self.attach("note.pdf", mime="application/pdf")
        (self.messages / "Attachments/broken.jpg").write_bytes(b"not a picture")
        self.attach("broken.jpg")
        found = self.scan()
        self.assertEqual(
            {name: (e["status"], e.get("group")) for name, e in found.items()},
            {
                "in-library.jpg": ("have", None),
                "trashed.jpg": ("trashed", None),
                "shared.jpg": ("shared", None),
                "camera.jpg": ("new", "photo"),
                "camera-small.jpg": ("repeat", None),
                "untagged.jpg": ("new", "photo"),
                "meme.png": ("new", "saved"),
                "gone.jpg": ("missing", None),
                "broken.jpg": ("unreadable", None),
            },
        )
        self.assertEqual(found["in-library.jpg"]["photos_uuid"], UUIDS[1])
        self.assertEqual((found["camera.jpg"]["sender"], found["camera.jpg"]["chat"]), ("+15550100", "Trip"))
        self.assertTrue((self.out / "sheet-photo-01.jpg").exists())

    def test_same_layout_in_another_shape_is_not_a_match(self):
        self.attach("stretched.jpg", picture(1, (640, 200)))
        self.assertEqual(self.scan()["stretched.jpg"]["status"], "new")

    def test_seconds_and_nanoseconds_dates_and_bounds(self):
        self.attach("old.jpg", picture(20), date=500_000_000)
        self.attach("current.jpg", picture(21), date=700_000_000 * 10**9)
        found = self.scan()
        self.assertEqual(found["old.jpg"]["sent_at"], "2016-11-05T00:53:20+00:00")
        self.assertEqual(found["current.jpg"]["sent_at"], "2023-03-08T20:26:40+00:00")
        self.assertEqual(set(self.scan("--since", "2020-01-01")), {"current.jpg"})

    def test_video(self):
        movie = self.messages / "Attachments/clip.mov"
        source = ["-f", "lavfi", "-i", "testsrc=duration=2:size=320x240"]
        subprocess.run(["ffmpeg", "-v", "error", *source, movie], check=True)
        self.attach("clip.mov", mime="video/quicktime")
        clip = self.scan()["clip.mov"]
        self.assertEqual((clip["status"], clip["group"], round(clip["seconds"])), ("new", "video", 2))

    def test_import_is_limited_dated_captioned_and_resumable(self):
        for n, name in enumerate(("a.png", "b.png", "c.png")):
            self.attach(name, picture(30 + n), mime="image/png")
        self.scan()
        photos = []

        def add(paths, album, skip_duplicate_check):
            photos.append(types.SimpleNamespace(uuid=f"u{len(photos)}", path=paths[0], date=None))
            return photos[-1:]

        library = MagicMock()
        library.import_photos.side_effect = add
        module = types.SimpleNamespace(PhotosLibrary=lambda: library)
        names = self.root / "names.json"
        names.write_text('{"+15550100": "Sam"}')
        command = ["import", "--out", self.out, "--album", "Texts", "--groups", "saved", "--skip", "2"]
        with patch.dict(sys.modules, photoscript=module), patch.object(mm.time, "sleep"):
            for _ in range(2):
                with self.assertRaises(SystemExit) as stop:
                    self.run_main(*command, "--names", names)
                self.assertFalse(stop.exception.code)
        self.assertEqual([Path(p.path).name for p in photos], ["a.png", "c.png"])
        self.assertEqual(photos[0].date.astimezone(mm.UTC).isoformat(), "2016-11-05T00:53:20+00:00")
        self.assertEqual((photos[0].keywords, photos[0].description), (["texted", "Trip"], "Texted by Sam in Trip"))

    def test_hidden_burst_frame_is_journaled_so_a_rerun_cannot_add_it_again(self):
        self.attach("a.png", picture(40), mime="image/png")
        self.attach("b.png", picture(41), mime="image/png")
        size = self.scan()["a.png"]["bytes"]
        with sqlite3.connect(self.library / "database/Photos.sqlite") as db:
            db.execute("INSERT INTO ZASSET VALUES (9, 'late', 0, 0, 0, 6, 1, 1, ?)", (mm.time.time() - mm.APPLE_EPOCH,))
            db.execute("INSERT INTO ZADDITIONALASSETATTRIBUTES VALUES (9, ?, 'a.png')", (size,))
        db.close()
        library = MagicMock()
        library.import_photos.return_value = []
        module = types.SimpleNamespace(PhotosLibrary=lambda: library)
        command = ["import", "--out", self.out, "--library", self.library, "--album", "Texts", "--groups", "saved"]
        with (
            patch.dict(sys.modules, photoscript=module),
            patch.object(mm.time, "sleep"),
            patch("sys.stderr"),
            self.assertRaises(SystemExit) as stop,
        ):
            self.run_main(*command)
        self.assertTrue(stop.exception.code)  # b.png really failed
        journal = [json.loads(line) for line in (self.out / "imported.ndjson").read_text().splitlines()]
        self.assertEqual([(j["n"], j["uuid"]) for j in journal], [(1, "late")])


if __name__ == "__main__":
    unittest.main()
