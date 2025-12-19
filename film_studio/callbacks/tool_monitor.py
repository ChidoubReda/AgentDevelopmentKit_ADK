"""
Tool Monitor Callback - Tool Execution Tracking
Monitors tool calls with parameters and outputs
"""
import logging
from datetime import datetime
from typing import Any, Dict


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ToolMonitor")


class ToolMonitorCallback:
    """Callback for monitoring tool executions"""
    
    def __init__(self):
        self.tool_stats = {}
    
    def on_tool_start(self, tool_name: str, inputs: Dict = None, **kwargs):
        """
        Called when a tool execution starts.
        
        Args:
            tool_name: Name of the tool being called
            inputs: Input parameters for the tool
            **kwargs: Additional context
        """
        timestamp = datetime.now().isoformat()
        
        logger.info(f"🔧 TOOL CALL: {tool_name}")
        
        if inputs:
            # Log inputs (truncate if too long)
            inputs_str = str(inputs)
            if len(inputs_str) > 200:
                inputs_str = inputs_str[:200] + "..."
            logger.info(f"   Inputs: {inputs_str}")
        
        # Track tool usage
        if tool_name not in self.tool_stats:
            self.tool_stats[tool_name] = {
                "calls": 0,
                "successes": 0,
                "failures": 0,
                "total_time": 0
            }
        
        self.tool_stats[tool_name]["calls"] += 1
        self.tool_stats[tool_name]["last_start"] = timestamp
    
    def on_tool_end(self, tool_name: str, output: Any = None, **kwargs):
        """
        Called when a tool execution completes successfully.
        
        Args:
            tool_name: Name of the tool
            output: Output returned by the tool
            **kwargs: Additional context
        """
        timestamp = datetime.now().isoformat()
        
        logger.info(f"✅ TOOL SUCCESS: {tool_name}")
        
        # Log output (truncate if too long)
        if output:
            output_str = str(output)
            if len(output_str) > 200:
                output_str = output_str[:200] + "..."
            logger.info(f"   Output: {output_str}")
        
        # Update statistics
        if tool_name in self.tool_stats:
            self.tool_stats[tool_name]["successes"] += 1
            
            # Calculate execution time
            if "last_start" in self.tool_stats[tool_name]:
                start_time = datetime.fromisoformat(self.tool_stats[tool_name]["last_start"])
                end_time = datetime.fromisoformat(timestamp)
                duration = (end_time - start_time).total_seconds()
                
                self.tool_stats[tool_name]["total_time"] += duration
                logger.info(f"   Duration: {duration:.2f}s")
    
    def on_tool_error(self, tool_name: str, error: Exception, **kwargs):
        """
        Called when a tool execution fails.
        
        Args:
            tool_name: Name of the tool
            error: Exception that occurred
            **kwargs: Additional context
        """
        logger.error(f"❌ TOOL ERROR: {tool_name}")
        logger.error(f"   Error: {str(error)}")
        
        # Update statistics
        if tool_name in self.tool_stats:
            self.tool_stats[tool_name]["failures"] += 1
    
    def get_statistics(self) -> Dict:
        """
        Get tool usage statistics.
        
        Returns:
            Dictionary with tool statistics
        """
        stats = {}
        for tool_name, data in self.tool_stats.items():
            avg_time = data["total_time"] / data["calls"] if data["calls"] > 0 else 0
            success_rate = data["successes"] / data["calls"] * 100 if data["calls"] > 0 else 0
            
            stats[tool_name] = {
                "total_calls": data["calls"],
                "successes": data["successes"],
                "failures": data["failures"],
                "success_rate": round(success_rate, 2),
                "average_execution_time": round(avg_time, 2)
            }
        return stats
    
    def print_summary(self):
        """Print a summary of tool usage"""
        logger.info("=" * 60)
        logger.info("TOOL USAGE SUMMARY")
        logger.info("=" * 60)
        
        stats = self.get_statistics()
        total_calls = sum(s["total_calls"] for s in stats.values())
        
        logger.info(f"\nTotal Tool Calls: {total_calls}")
        
        logger.info("\nPer-Tool Breakdown:")
        for tool_name, data in stats.items():
            logger.info(f"\n  {tool_name}:")
            logger.info(f"    Total Calls: {data['total_calls']}")
            logger.info(f"    Successes: {data['successes']}")
            logger.info(f"    Failures: {data['failures']}")
            logger.info(f"    Success Rate: {data['success_rate']}%")
            logger.info(f"    Avg Time: {data['average_execution_time']}s")
        
        logger.info("=" * 60)


# Global callback instance
tool_monitor = ToolMonitorCallback()
