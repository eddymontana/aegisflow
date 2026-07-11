import sys
import os
from typing import List, Dict, Any

class AgentContextManager:
    """
    Enterprise-grade sliding context manager to dynamically optimize 
    LLM memory usage and prevent token overflow issues.
    """
    def __init__(self, max_token_threshold: int = 4000):
        self.max_token_threshold = max_token_threshold
        self.history: List[Dict[str, Any]] = []

    def add_message(self, role: str, content: str):
        """Appends a new interaction turn to the tracked local context state."""
        self.history.append({"role": role, "content": content})
        self._optimize_context_window()

    def _estimate_token_count(self, text: str) -> int:
        """
        Calculates a fast, localized token approximation baseline.
        Standard enterprise metric: ~4 characters per token.
        """
        return len(text) // 4

    def _optimize_context_window(self):
        """
        CRITICAL PERFORMANCE BENCHMARK: Dynamically truncates older, 
        volatile interactions if the estimated token usage violates the threshold bounds.
        """
        total_tokens = sum(self._estimate_token_count(msg["content"]) for msg in self.history)
        
        # Evict oldest history frames sequentially until memory drops back under security limits
        while total_tokens > self.max_token_threshold and len(self.history) > 1:
            removed_msg = self.history.pop(0)
            total_tokens -= self._estimate_token_count(removed_msg["content"])
            print(f"♻️ [CONTEXT SKILL]: Evicted oldest history frame to respect enterprise token boundary limit.")

    def get_optimized_payload(self) -> List[Dict[str, Any]]:
        """Returns the clean, bounded context payload ready for Gemini consumption."""
        return self.history

    def clear_context(self):
        """Explicitly zeroes out runtime context strings to fulfill data sanitation compliance requirements."""
        self.history.clear()
