import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from app.rag import vectorstore


class VectorStoreTests(unittest.TestCase):
    def test_hugging_face_embedding_dimension(self):
        self.assertEqual(
            vectorstore.get_embedding_dimension(
                "sentence-transformers/all-MiniLM-L6-v2"
            ),
            384,
        )

    def test_dimension_mismatch_does_not_delete_pinecone_index(self):
        pinecone_client = Mock()
        pinecone_client.list_indexes.return_value = [{"name": "existing-index"}]
        pinecone_client.describe_index.return_value = SimpleNamespace(dimension=1536)
        settings = SimpleNamespace(
            pinecone_api_key="test-key",
            pinecone_index_name="existing-index",
            pinecone_namespace="test-namespace",
            embedding_model="sentence-transformers/all-MiniLM-L6-v2",
        )

        with (
            patch.object(vectorstore, "settings", settings),
            patch.object(vectorstore, "Pinecone", return_value=pinecone_client),
        ):
            with self.assertRaisesRegex(ValueError, "requires dimension 384"):
                vectorstore.ensure_index()

        pinecone_client.delete_index.assert_not_called()


if __name__ == "__main__":
    unittest.main()
