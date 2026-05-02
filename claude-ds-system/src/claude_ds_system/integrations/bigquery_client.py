from __future__ import annotations

import pandas as pd
from google.cloud import bigquery

from claude_ds_system.config import get_settings


class BigQueryService:
    def __init__(self) -> None:
        settings = get_settings()
        self.project = settings.bq_project_id or settings.gcp_project_id
        self.client = bigquery.Client(project=self.project)

    def query_df(self, sql: str) -> pd.DataFrame:
        return self.client.query(sql).to_dataframe()

    def session_feature_sql(self, events_table: str, lookback_minutes: int = 70) -> str:
        return f"""
        SELECT
          user_id,
          session_id,
          COUNTIF(event_name = 'view_item') AS item_views_{lookback_minutes}m,
          COUNTIF(event_name = 'add_to_cart') AS carts_{lookback_minutes}m,
          COUNT(DISTINCT product_id) AS distinct_products_{lookback_minutes}m,
          COUNT(DISTINCT category_id) AS distinct_categories_{lookback_minutes}m,
          MAX(event_ts) AS last_event_ts
        FROM `{events_table}`
        WHERE event_ts >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL {lookback_minutes} MINUTE)
        GROUP BY user_id, session_id
        """
