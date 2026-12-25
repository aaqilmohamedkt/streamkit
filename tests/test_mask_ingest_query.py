import unittest

from streamkit.ingest import mask_ingest


class MaskIngestQueryTests(unittest.TestCase):
    def test_rtmp_keeps_normal_query(self):
        masked = mask_ingest("rtmp://example.org/live/key123?backup=1")
        self.assertTrue(masked.endswith("?backup=1"))
        self.assertNotIn("key123", masked)

    def test_rtmp_masks_secret_query(self):
        masked = mask_ingest("rtmp://example.org/live/key123?token=abc123")
        self.assertNotIn("abc123", masked)
        self.assertIn("token=", masked)

    def test_rtmp_without_query_unchanged_shape(self):
        masked = mask_ingest("rtmp://example.org/live/key123")
        self.assertNotIn("?", masked)
        self.assertNotIn("key123", masked)


if __name__ == "__main__":
    unittest.main()
