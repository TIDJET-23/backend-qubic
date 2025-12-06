"""
n8n Webhook Service
Handles sending alerts to n8n workflows (MOCKED)
"""
from typing import Dict, Any, Optional
from datetime import datetime
import random


class N8NWebhookService:
    """
    Service for sending alerts to n8n workflows

    NOTE: This is MOCKED - actual webhook calls are simulated
    In production, this would make real HTTP requests to n8n
    """

    def __init__(self, webhook_url: Optional[str] = None):
        self.webhook_url = webhook_url
        self.sent_webhooks = []  # Track sent webhooks for debugging

    async def send_alert(
        self,
        alert_type: str,
        severity: str,
        message: str,
        data: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Send an alert to n8n webhook

        Args:
            alert_type: Type of alert (whale_dump, shadow_wallet, etc.)
            severity: Alert severity (LOW, MEDIUM, HIGH, CRITICAL)
            message: Human-readable alert message
            data: Additional data to send

        Returns:
            Mocked webhook response
        """

        # MOCK: Simulate sending webhook
        webhook_payload = {
            "alert_type": alert_type,
            "severity": severity,
            "message": message,
            "data": data or {},
            "timestamp": datetime.utcnow().isoformat(),
            "source": "QUBIC_AEGIS",
        }

        # Simulate webhook "sending"
        result = {
            "status": "mocked",
            "webhook_url": self.webhook_url or "MOCKED_WEBHOOK",
            "payload": webhook_payload,
            "simulated_response": {
                "status_code": 200,
                "message": "Webhook received successfully (MOCKED)",
                "workflow_triggered": True,
                "execution_id": f"mock_exec_{random.randint(1000, 9999)}",
            },
            "sent_at": datetime.utcnow().isoformat(),
        }

        # Track for debugging
        self.sent_webhooks.append(result)

        print(f"🔔 [MOCK] Webhook sent: {alert_type} - {severity}")

        return result

    async def send_agent_result(
        self,
        agent_name: str,
        analysis: Dict[str, Any],
        severity: str = "MEDIUM"
    ) -> Dict[str, Any]:
        """
        Send agent analysis result to n8n

        Args:
            agent_name: Name of the agent
            analysis: Agent analysis result
            severity: Alert severity

        Returns:
            Mocked webhook response
        """

        message = f"{agent_name} completed analysis with {severity} severity alert"

        return await self.send_alert(
            alert_type=f"agent_{agent_name.lower().replace(' ', '_')}",
            severity=severity,
            message=message,
            data=analysis
        )

    def get_sent_webhooks(self, limit: int = 10) -> list:
        """Get recent sent webhooks for debugging"""
        return self.sent_webhooks[-limit:]

    def clear_history(self):
        """Clear webhook history"""
        self.sent_webhooks = []
