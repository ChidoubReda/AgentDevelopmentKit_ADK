"""
Agent Monitor Callback - Agent Lifecycle Tracking
Logs when agents start and complete tasks
"""
import logging
from datetime import datetime
from typing import Any, Dict


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger("AgentMonitor")


class AgentMonitorCallback:
    """Callback for monitoring agent lifecycle events"""
    
    def __init__(self):
        self.agent_stats = {}
    
    def on_agent_start(self, agent_name: str, task: str = None, **kwargs):
        """
        Called when an agent starts executing.
        
        Args:
            agent_name: Name of the agent
            task: Description of the task
            **kwargs: Additional context
        """
        timestamp = datetime.now().isoformat()
        
        logger.info(f"🎬 AGENT START: {agent_name}")
        if task:
            logger.info(f"   Task: {task}")
        
        # Track start time
        if agent_name not in self.agent_stats:
            self.agent_stats[agent_name] = {
                "executions": 0,
                "total_time": 0,
                "errors": 0
            }
        
        self.agent_stats[agent_name]["last_start"] = timestamp
        self.agent_stats[agent_name]["executions"] += 1
    
    def on_agent_end(self, agent_name: str, status: str = "success", result: Any = None, **kwargs):
        """
        Called when an agent completes execution.
        
        Args:
            agent_name: Name of the agent
            status: Execution status (success, error, etc.)
            result: Result returned by the agent
            **kwargs: Additional context
        """
        timestamp = datetime.now().isoformat()
        
        logger.info(f"✅ AGENT END: {agent_name} (Status: {status})")
        
        # Calculate execution time
        if agent_name in self.agent_stats and "last_start" in self.agent_stats[agent_name]:
            start_time = datetime.fromisoformat(self.agent_stats[agent_name]["last_start"])
            end_time = datetime.fromisoformat(timestamp)
            duration = (end_time - start_time).total_seconds()
            
            self.agent_stats[agent_name]["total_time"] += duration
            logger.info(f"   Duration: {duration:.2f}s")
        
        if status == "error":
            self.agent_stats[agent_name]["errors"] += 1
    
    def on_agent_error(self, agent_name: str, error: Exception, **kwargs):
        """
        Called when an agent encounters an error.
        
        Args:
            agent_name: Name of the agent
            error: Exception that occurred
            **kwargs: Additional context
        """
        logger.error(f"❌ AGENT ERROR: {agent_name}")
        logger.error(f"   Error: {str(error)}")
        
        if agent_name in self.agent_stats:
            self.agent_stats[agent_name]["errors"] += 1
    
    def get_statistics(self) -> Dict:
        """
        Get statistics for all monitored agents.
        
        Returns:
            Dictionary with agent statistics
        """
        stats = {}
        for agent_name, data in self.agent_stats.items():
            avg_time = data["total_time"] / data["executions"] if data["executions"] > 0 else 0
            stats[agent_name] = {
                "total_executions": data["executions"],
                "total_errors": data["errors"],
                "average_execution_time": round(avg_time, 2),
                "success_rate": round((data["executions"] - data["errors"]) / data["executions"] * 100, 2)
                if data["executions"] > 0 else 0
            }
        return stats
    
    def print_summary(self):
        """Print a summary of agent statistics"""
        logger.info("=" * 60)
        logger.info("AGENT MONITORING SUMMARY")
        logger.info("=" * 60)
        
        stats = self.get_statistics()
        for agent_name, data in stats.items():
            logger.info(f"\n{agent_name}:")
            logger.info(f"  Executions: {data['total_executions']}")
            logger.info(f"  Errors: {data['total_errors']}")
            logger.info(f"  Success Rate: {data['success_rate']}%")
            logger.info(f"  Avg Time: {data['average_execution_time']}s")
        
        logger.info("=" * 60)


# Global callback instance
agent_monitor = AgentMonitorCallback()
