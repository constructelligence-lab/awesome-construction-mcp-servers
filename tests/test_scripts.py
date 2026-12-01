import sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import refresh  # noqa: E402


class Stale(unittest.TestCase):
    def test_threshold(self):
        self.assertTrue(refresh.is_stale("2024-12-01", "2026-11-25"))
        self.assertFalse(refresh.is_stale("2026-01-01", "2026-11-25"))
        self.assertFalse(refresh.is_stale("", "2026-11-25"))


class Rendering(unittest.TestCase):
    def test_licence_note_replaces_custom(self):
        row = {"name": "x", "kind": "github", "url": "https://github.com/a/b", "category": "c",
               "what_it_does": "w", "caveat": "caveat long enough", "licence_note": "PolyForm Noncommercial 1.0.0"}
        orig = refresh.api
        refresh.api = lambda path, auth: (200, {"full_name": "a/b", "license": {"spdx_id": "NOASSERTION"},
            "language": "Python", "pushed_at": "2026-01-01T00:00:00Z", "created_at": "2026-01-01T00:00:00Z",
            "stargazers_count": 1, "archived": False, "description": "", "html_url": "https://github.com/a/b"})
        try:
            entries, _ = refresh.collect([row], None)
        finally:
            refresh.api = orig
        self.assertEqual(entries[0]["licence"], "PolyForm Noncommercial 1.0.0")

    def test_licence_note_ignored_when_api_knows(self):
        row = {"name": "x", "kind": "github", "url": "https://github.com/a/b", "category": "c",
               "what_it_does": "w", "caveat": "caveat long enough", "licence_note": "CC BY 4.0"}
        orig = refresh.api
        refresh.api = lambda path, auth: (200, {"full_name": "a/b", "license": {"spdx_id": "MIT"},
            "language": "Python", "pushed_at": "2026-01-01T00:00:00Z", "created_at": "2026-01-01T00:00:00Z",
            "stargazers_count": 1, "archived": False, "description": "", "html_url": "https://github.com/a/b"})
        try:
            entries, _ = refresh.collect([row], None)
        finally:
            refresh.api = orig
        self.assertEqual(entries[0]["licence"], "MIT")


class Abort(unittest.TestCase):
    def test_rate_limit_writes_nothing(self):
        orig_api, orig_load, orig_index = refresh.api, refresh.load_sources, refresh.INDEX
        import tempfile
        tmp = Path(tempfile.mkdtemp()) / "servers.json"
        refresh.api = lambda path, auth: (403, {"message": "rate limit"})
        refresh.load_sources = lambda: [{"name": "x", "kind": "github", "url": "https://github.com/a/b", "category": "c",
                                          "what_it_does": "w", "caveat": "caveat long enough"}]
        refresh.INDEX = tmp
        try:
            self.assertEqual(refresh.main([]), 2)
        finally:
            refresh.api, refresh.load_sources, refresh.INDEX = orig_api, orig_load, orig_index
        self.assertFalse(tmp.exists())


if __name__ == "__main__":
    unittest.main()
