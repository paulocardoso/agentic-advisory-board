from dataclasses import dataclass


@dataclass
class MetricSnapshot:
    deployments_per_week: float = 3.0
    change_failure_rate: float = 0.1
    lead_time_days: float = 2.5


    @classmethod
    def load(cls):
        # Replace with real data sources (Datadog, Grafana, Snowflake ...)
        return cls()