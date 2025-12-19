'''
Segmentação de clientes usando análise RFM.
Recência, Frequência e Valor Monetário.
'''

import pandas as pd
import numpy as np
from datetime import datetime
from loguru import logger


class RFMSegmentation:
    '''Implementa segmentação RFM para base de clientes.'''

    SEGMENTS = {
        (4, 4, 4): "Champions",
        (4, 4, 3): "Champions",
        (3, 4, 4): "Loyal Customers",
        (3, 3, 3): "Loyal Customers",
        (4, 3, 3): "Potential Loyalists",
        (4, 2, 2): "New Customers",
        (1, 4, 4): "At Risk",
        (1, 3, 3): "At Risk",
        (1, 2, 2): "About to Sleep",
        (1, 1, 1): "Lost",
    }

    def __init__(self, df: pd.DataFrame, analysis_date: datetime = None):
        self.df = df.copy()
        self.analysis_date = analysis_date or datetime.now()
        self.rfm = None

    def compute_rfm(self, customer_col: str, date_col: str, amount_col: str):
        '''Calcula métricas RFM por cliente.'''
        logger.info("📊 Calculando RFM...")
        self.df[date_col] = pd.to_datetime(self.df[date_col])

        self.rfm = self.df.groupby(customer_col).agg(
            recency  = (date_col,   lambda x: (self.analysis_date - x.max()).days),
            frequency= (date_col,   "count"),
            monetary = (amount_col, "sum")
        ).reset_index()

        logger.info(f"✅ RFM calculado para {len(self.rfm)} clientes.")
        return self

    def score_rfm(self, quantiles: int = 4):
        '''Atribui scores 1-4 para cada dimensão RFM.'''
        self.rfm["R_score"] = pd.qcut(self.rfm["recency"],   q=quantiles, labels=range(quantiles, 0, -1)).astype(int)
        self.rfm["F_score"] = pd.qcut(self.rfm["frequency"].rank(method="first"), q=quantiles, labels=range(1, quantiles+1)).astype(int)
        self.rfm["M_score"] = pd.qcut(self.rfm["monetary"],  q=quantiles, labels=range(1, quantiles+1)).astype(int)
        self.rfm["RFM_score"] = (
            self.rfm["R_score"].astype(str) +
            self.rfm["F_score"].astype(str) +
            self.rfm["M_score"].astype(str)
        )
        return self

    def assign_segments(self):
        '''Classifica clientes em segmentos estratégicos.'''
        def get_segment(row):
            key = (row["R_score"], row["F_score"], row["M_score"])
            return self.SEGMENTS.get(key, "Needs Attention")

        self.rfm["segment"] = self.rfm.apply(get_segment, axis=1)
        logger.info("✅ Segmentos atribuídos.")
        return self

    def get_segment_summary(self) -> pd.DataFrame:
        '''Retorna resumo por segmento.'''
        return self.rfm.groupby("segment").agg(
            total_clientes = ("segment", "count"),
            recencia_media = ("recency", "mean"),
            frequencia_media = ("frequency", "mean"),
            receita_total = ("monetary", "sum"),
            receita_media = ("monetary", "mean")
        ).round(2).sort_values("receita_total", ascending=False)

    def run(self, customer_col, date_col, amount_col) -> pd.DataFrame:
        return (self
                .compute_rfm(customer_col, date_col, amount_col)
                .score_rfm()
                .assign_segments()
                .rfm)
