import unittest
from unittest.mock import patch

from langchain_core.messages import AIMessage

from app.rag.state import RouteDecision
from app.rag.workflow import structured_output


class WorkflowTests(unittest.TestCase):
    @patch("app.rag.workflow.llm")
    def test_structured_output_parses_local_model_json(self, mock_llm):
        mock_llm.return_value.invoke.return_value = AIMessage(
            content='{"route":"direct"}'
        )

        result = structured_output(RouteDecision, "Classify the greeting.")

        self.assertEqual(result.route, "direct")


if __name__ == "__main__":
    unittest.main()
