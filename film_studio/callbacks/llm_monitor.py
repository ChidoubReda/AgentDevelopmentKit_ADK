"""
LLM Monitor Callback - Token Usage Tracking
Monitors LLM calls and tracks token consumption
"""
import logging
from datetime import datetime
from typing import Dict, Any


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("LLMMonitor")


class LLMMonitorCallback:
    """Callback for monitoring LLM usage and token consumption"""
    
    def __init__(self):
        self.llm_stats = {}
        self.total_tokens = 0
        self.total_calls = 0
    
    def on_llm_start(self, model_name: str, prompt: str = None, **kwargs):
        """
        Called when an LLM call starts.
        
        Args:
            model_name: Name of the model being called
            prompt: The prompt being sent (optional)
            **kwargs: Additional context
        """
        logger.info(f"🤖 LLM CALL: {model_name}")
        
        if prompt and len(prompt) < 100:
            logger.debug(f"   Prompt preview: {prompt[:100]}...")
    
    def on_llm_end(self, model_name: str, response: Any = None, token_usage: Dict = None, **kwargs):
        """
        Called when an LLM call completes.
        
        Args:
            model_name: Name of the model
            response: Response from the model
            token_usage: Dictionary with token counts (prompt_tokens, completion_tokens, total_tokens)
            **kwargs: Additional context
        """
        if model_name not in self.llm_stats:
            self.llm_stats[model_name] = {
                "calls": 0,
                "total_tokens": 0,
                "prompt_tokens": 0,
                "completion_tokens": 0,
                "estimated_cost": 0.0
            }
        
        self.llm_stats[model_name]["calls"] += 1
        self.total_calls += 1
        
        # Track token usage if provided
        if token_usage:
            prompt_tokens = token_usage.get("prompt_tokens", 0)
            completion_tokens = token_usage.get("completion_tokens", 0)
            total = token_usage.get("total_tokens", prompt_tokens + completion_tokens)
            
            self.llm_stats[model_name]["prompt_tokens"] += prompt_tokens
            self.llm_stats[model_name]["completion_tokens"] += completion_tokens
            self.llm_stats[model_name]["total_tokens"] += total
            self.total_tokens += total
            
            # Estimate cost (approximate pricing)
            cost = self._estimate_cost(model_name, prompt_tokens, completion_tokens)
            self.llm_stats[model_name]["estimated_cost"] += cost
            
            logger.info(f"   Tokens: {total} (prompt: {prompt_tokens}, completion: {completion_tokens})")
            logger.info(f"   Estimated cost: ${cost:.6f}")
        else:
            logger.info(f"   Token usage not available")
    
    def on_llm_error(self, model_name: str, error: Exception, **kwargs):
        """
        Called when an LLM call fails.
        
        Args:
            model_name: Name of the model
            error: Exception that occurred
            **kwargs: Additional context
        """
        logger.error(f"❌ LLM ERROR: {model_name}")
        logger.error(f"   Error: {str(error)}")
    
    def _estimate_cost(self, model_name: str, prompt_tokens: int, completion_tokens: int) -> float:
        """
        Estimate cost based on model and token usage.
        Note: These are approximate rates as of 2024.
        
        Args:
            model_name: Name of the model
            prompt_tokens: Number of prompt tokens
            completion_tokens: Number of completion tokens
            
        Returns:
            Estimated cost in USD
        """
        # Approximate pricing per 1M tokens
        pricing = {
            "gemini-2.5-flash": {"prompt": 0.075, "completion": 0.30},  # per 1M tokens
            "gemini-2.0-flash": {"prompt": 0.075, "completion": 0.30},
            "gemini-1.5-flash": {"prompt": 0.075, "completion": 0.30},
            "gemini-1.5-pro": {"prompt": 1.25, "completion": 5.0},
            "ollama": {"prompt": 0.0, "completion": 0.0},  # Local, free
        }
        
        # Find matching pricing
        model_pricing = None
        for key in pricing:
            if key in model_name.lower():
                model_pricing = pricing[key]
                break
        
        if not model_pricing:
            # Default to free for unknown (likely Ollama)
            return 0.0
        
        # Calculate cost
        prompt_cost = (prompt_tokens / 1_000_000) * model_pricing["prompt"]
        completion_cost = (completion_tokens / 1_000_000) * model_pricing["completion"]
        
        return prompt_cost + completion_cost
    
    def get_statistics(self) -> Dict:
        """
        Get LLM usage statistics.
        
        Returns:
            Dictionary with statistics per model and totals
        """
        return {
            "total_calls": self.total_calls,
            "total_tokens": self.total_tokens,
            "total_estimated_cost": sum(stats["estimated_cost"] for stats in self.llm_stats.values()),
            "models": self.llm_stats
        }
    
    def print_summary(self):
        """Print a summary of LLM usage"""
        logger.info("=" * 60)
        logger.info("LLM USAGE SUMMARY")
        logger.info("=" * 60)
        
        stats = self.get_statistics()
        logger.info(f"\nTotal LLM Calls: {stats['total_calls']}")
        logger.info(f"Total Tokens Used: {stats['total_tokens']:,}")
        logger.info(f"Total Estimated Cost: ${stats['total_estimated_cost']:.6f}")
        
        logger.info("\nPer-Model Breakdown:")
        for model_name, data in stats['models'].items():
            logger.info(f"\n  {model_name}:")
            logger.info(f"    Calls: {data['calls']}")
            logger.info(f"    Total Tokens: {data['total_tokens']:,}")
            logger.info(f"    Prompt Tokens: {data['prompt_tokens']:,}")
            logger.info(f"    Completion Tokens: {data['completion_tokens']:,}")
            logger.info(f"    Estimated Cost: ${data['estimated_cost']:.6f}")
        
        logger.info("=" * 60)


# Global callback instance
llm_monitor = LLMMonitorCallback()
