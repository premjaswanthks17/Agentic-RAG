import unittest
from unittest.mock import patch

from langchain_core.exceptions import OutputParserException
from langchain_core.messages import AIMessage

from app.rag.state import RouteDecision
from app.rag.workflow import route_after_router, route_question, structured_output


class WorkflowTests(unittest.TestCase):
    @patch("app.rag.workflow.llm")
    def test_structured_output_parses_local_model_json(self, mock_llm):
        mock_llm.return_value.invoke.return_value = AIMessage(
            content='{"route":"direct"}'
        )

        result = structured_output(RouteDecision, "Classify the greeting.")

        self.assertEqual(result.route, "direct")

    @patch("app.rag.workflow.structured_output")
    def test_greeting_routes_directly_without_model_classification(self, mock_structured):
        state = {"question": "Hi!", "trace": []}

        result = route_question(state)

        self.assertEqual(result["source_used"], "direct")
        mock_structured.assert_not_called()

    @patch("app.rag.workflow.structured_output")
    def test_current_update_routes_to_web_before_private_kb(self, mock_structured):
        for question in (
            "What is the latest Microsoft Teams outage guidance?",
            "What is Google's new update?",
        ):
            with self.subTest(question=question):
                state = {"question": question, "trace": []}

                result = route_question(state)

                self.assertEqual(result["source_used"], "web")
                self.assertEqual(
                    route_after_router({**state, **result}),
                    "search_web",
                )
        mock_structured.assert_not_called()

    @patch("app.rag.workflow.structured_output")
    def test_google_product_question_routes_to_web(self, mock_structured):
        state = {"question": "What is Google Ads?", "trace": []}

        result = route_question(state)

        self.assertEqual(result["source_used"], "web")
        mock_structured.assert_not_called()

    @patch("app.rag.workflow.structured_output")
    def test_invalid_router_output_falls_back_to_private_kb(self, mock_structured):
        mock_structured.side_effect = OutputParserException("invalid route")
        state = {"question": "Can you explain this issue?", "trace": []}

        with self.assertLogs("app.rag.workflow", level="WARNING"):
            result = route_question(state)

        self.assertEqual(result["source_used"], "kb")
        self.assertIn("invalid", result["trace"][-1])


if __name__ == "__main__":
    unittest.main()
