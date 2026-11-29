
import json
import unittest
from pathlib import Path
from collections import Counter


class TestRecommendations(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parent / "data" / "anime.json"

        with path.open(encoding="utf-8") as file:
            cls.animes = json.load(file)

    def test_catalog_not_empty(self):
        self.assertGreater(len(self.animes), 0)

    def test_unique_ids(self):
        ids = [anime["id"] for anime in self.animes]
        self.assertEqual(len(ids), len(set(ids)))

    def test_required_fields(self):
        required = {
            "id", "t", "g", "f", "y",
            "franchise", "r", "rs", "rm", "rf"
        }

        for anime in self.animes:
            self.assertTrue(required.issubset(anime.keys()))

    def test_valid_recommendation_indices(self):
        for anime in self.animes:
            for field in ("r", "rs", "rm", "rf"):
                for index, similarity in anime[field]:
                    self.assertTrue(
                        0 <= index < len(self.animes)
                    )

    def test_similarity_range(self):
        for anime in self.animes:
            for field in ("r", "rs", "rm", "rf"):
                for index, similarity in anime[field]:
                    self.assertTrue(0 <= similarity <= 1)

    def test_similarity_order(self):
        for anime in self.animes:
            for field in ("r", "rs", "rm", "rf"):
                scores = [
                    similarity
                    for index, similarity in anime[field]
                ]

                self.assertEqual(
                    scores,
                    sorted(scores, reverse=True)
                )

    def test_no_self_recommendation(self):
        for i, anime in enumerate(self.animes):
            for field in ("r", "rs", "rm", "rf"):
                indices = [
                    index for index, similarity in anime[field]
                ]

                self.assertNotIn(i, indices)

    def test_series_franchise_diversity(self):
        for anime in self.animes:
            franchises = [
                self.animes[index]["franchise"]
                for index, similarity in anime["rs"]
            ]

            self.assertEqual(
                len(franchises),
                len(set(franchises))
            )

    def test_series_format(self):
        for anime in self.animes:
            for index, similarity in anime["rs"]:
                self.assertEqual(
                    self.animes[index]["f"], "TV"
                )

    def test_movie_franchise_limit(self):
        for anime in self.animes:
            franchises = Counter(
                self.animes[index]["franchise"]
                for index, similarity in anime["rm"]
            )

            for count in franchises.values():
                self.assertLessEqual(count, 2)

    def test_movie_format(self):
        for anime in self.animes:
            for field in ("rm", "rf"):
                for index, similarity in anime[field]:
                    self.assertEqual(
                        self.animes[index]["f"], "Movie"
                    )

    def test_related_movies(self):
        for anime in self.animes:
            for index, similarity in anime["rf"]:
                self.assertEqual(
                    self.animes[index]["franchise"],
                    anime["franchise"]
                )

    def test_external_movies(self):
        for anime in self.animes:
            for index, similarity in anime["rm"]:
                self.assertNotEqual(
                    self.animes[index]["franchise"],
                    anime["franchise"]
                )

    def test_one_piece_movie_to_series(self):
        movie = next(
            anime for anime in self.animes
            if anime["t"] == "One Piece Film: Z"
        )

        related_series = [
            self.animes[index]
            for index, similarity in movie["rs"]
            if self.animes[index]["franchise"]
            == movie["franchise"]
        ]

        self.assertTrue(len(related_series) > 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
