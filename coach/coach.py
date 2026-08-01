"""Security Coach - Educational LLM-powered vulnerability explainer."""

import os
from typing import Any

from strix.coach.formatters import format_thinking
from strix.coach.prompts import SYSTEM_PROMPT, build_coach_context


class SecurityCoach:
    """Interactive coach for learning from Strix vulnerability findings."""

    def __init__(self, vulnerabilities: list[dict[str, Any]], model: str | None = None):
        """
        Initialize the Security Coach.

        Args:
            vulnerabilities: List of vulnerability dicts from Strix output
            model: LLM model to use (defaults to env STRIX_LLM or anthropic/claude-opus-5)
        """
        self.vulnerabilities = vulnerabilities
        self.model = model or os.getenv("STRIX_LLM") or "anthropic/claude-opus-5"
        self.conversation_history: dict[int, list[dict[str, str]]] = {}
        self.api_key = os.getenv("LLM_API_KEY")

        # Import client based on model provider
        self.client = self._init_client()

    def _init_client(self):
        """Initialize the appropriate LLM client based on model."""
        if not self.api_key:
            raise ValueError(
                "LLM_API_KEY not set. Please set STRIX_LLM and LLM_API_KEY environment variables."
            )

        model_prefix = self.model.split("/")[0].lower() if "/" in self.model else ""
        model_name = self.model.split("/")[1] if "/" in self.model else self.model

        if model_prefix in ("anthropic", "claude"):
            from anthropic import Anthropic

            return Anthropic(api_key=self.api_key)
        elif model_prefix in ("openai", "gpt", "groq"):
            # Groq uses OpenAI-compatible API
            if model_prefix == "groq":
                from openai import OpenAI
                return OpenAI(api_key=self.api_key, base_url="https://api.groq.com/openai/v1")
            else:
                from openai import OpenAI
                return OpenAI(api_key=self.api_key)
        else:
            # Default to Anthropic
            from anthropic import Anthropic

            return Anthropic(api_key=self.api_key)

    def _get_model_name(self) -> str:
        """Get the actual model name for the API call."""
        model_prefix = self.model.split("/")[0].lower() if "/" in self.model else ""
        model_name = self.model.split("/")[1] if "/" in self.model else self.model

        # Map to actual model names if needed
        if model_prefix in ("anthropic", "claude"):
            if model_name == "claude-opus-5":
                return "claude-3-5-sonnet-20241022"
            return model_name if "claude" in model_name else f"claude-3-5-{model_name}-20241022"

        return model_name

    def explain_vulnerability(self, vuln_index: int) -> str:
        """Get an educational explanation of a vulnerability."""
        if vuln_index < 0 or vuln_index >= len(self.vulnerabilities):
            return f"Invalid vulnerability index. Please choose 1-{len(self.vulnerabilities)}"

        vuln = self.vulnerabilities[vuln_index]
        context = build_coach_context(vuln)

        prompt = f"""{context}

Please explain this vulnerability to a developer in a friendly, educational way:
1. What is this vulnerability?
2. Why is it dangerous?
3. What's the real-world impact?
4. How can I fix it with code examples?
5. What best practices prevent similar issues?"""

        return self._call_coach(prompt, vuln_index)

    def ask_question(self, question: str, vuln_index: int) -> str:
        """Ask the coach a question about a specific vulnerability."""
        if vuln_index < 0 or vuln_index >= len(self.vulnerabilities):
            return f"Invalid vulnerability index. Please choose 1-{len(self.vulnerabilities)}"

        vuln = self.vulnerabilities[vuln_index]
        context = build_coach_context(vuln)

        prompt = f"""{context}

User question: {question}

Please answer the user's question about this vulnerability in a helpful, educational way."""

        return self._call_coach(prompt, vuln_index)

    def generate_fix(self, vuln_index: int, language: str = "python") -> str:
        """Generate secure code examples for fixing a vulnerability."""
        if vuln_index < 0 or vuln_index >= len(self.vulnerabilities):
            return f"Invalid vulnerability index. Please choose 1-{len(self.vulnerabilities)}"

        vuln = self.vulnerabilities[vuln_index]
        context = build_coach_context(vuln)

        prompt = f"""{context}

Please provide a secure code example that fixes this vulnerability in {language}.

Include:
1. A BEFORE section showing vulnerable code
2. An AFTER section showing the fixed code
3. Brief explanation of what changed and why

Make sure the code is production-ready and follows {language} best practices."""

        return self._call_coach(prompt, vuln_index)

    def _call_coach(self, prompt: str, vuln_index: int) -> str:
        """Call the LLM with the given prompt, maintaining conversation history."""
        if vuln_index not in self.conversation_history:
            self.conversation_history[vuln_index] = []

        # Add user message to history
        self.conversation_history[vuln_index].append({"role": "user", "content": prompt})

        # Call LLM
        model_name = self._get_model_name()
        model_prefix = self.model.split("/")[0].lower() if "/" in self.model else "anthropic"

        try:
            if model_prefix in ("anthropic", "claude"):
                response = self.client.messages.create(
                    model=model_name,
                    max_tokens=2048,
                    system=SYSTEM_PROMPT,
                    messages=self.conversation_history[vuln_index],
                )
                assistant_message = response.content[0].text
            else:
                # OpenAI API - use system message in the messages list
                messages = [{"role": "system", "content": SYSTEM_PROMPT}] + self.conversation_history[vuln_index]
                response = self.client.chat.completions.create(
                    model=model_name,
                    max_tokens=2048,
                    messages=messages,
                )
                assistant_message = response.choices[0].message.content

            # Add assistant response to history
            self.conversation_history[vuln_index].append(
                {"role": "assistant", "content": assistant_message}
            )

            return assistant_message

        except Exception as e:
            error_msg = f"Error calling LLM: {str(e)}\n\nTroubleshooting:\n"
            error_msg += "1. Check that LLM_API_KEY is set correctly\n"
            error_msg += "2. Verify your API key has valid quota\n"
            error_msg += f"3. Current model: {self.model}\n"
            error_msg += "4. Supported models: anthropic/claude-*, openai/gpt-*"
            return error_msg

    def clear_conversation(self, vuln_index: int) -> None:
        """Clear conversation history for a vulnerability."""
        if vuln_index in self.conversation_history:
            del self.conversation_history[vuln_index]
