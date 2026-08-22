"""Statistical risk scoring using robust z-scores over account-level outreach rates."""
from __future__ import annotations
import numpy as np
import pandas as pd

def account_risk(df: pd.DataFrame) -> pd.DataFrame:
    invites = df[df.event_type.eq("invite")].groupby("account_id").size().rename("invites")
    accepted = df[(df.event_type.eq("invite")) & (df.outcome.eq("accepted"))].groupby("account_id").size().rename("accepted")
    replies = df[df.outcome.eq("replied")].groupby("account_id").size().rename("replies")
    ghosted = df[df.outcome.eq("ghosted")].groupby("account_id").size().rename("ghosted")
    out = pd.concat([invites, accepted, replies, ghosted], axis=1).fillna(0)
    out["acceptance_rate"] = np.divide(out.accepted, out.invites, out=np.zeros(len(out)), where=out.invites.ne(0))
    out["reply_rate"] = out.replies / out.invites.replace(0, np.nan)
    out["ghost_rate"] = out.ghosted / out.invites.replace(0, np.nan)
    out = out.fillna(0)
    features = out[["acceptance_rate", "reply_rate", "ghost_rate"]]
    med = features.median()
    mad = (features - med).abs().median().replace(0, 1e-6)
    robust_z = 0.6745 * (features - med).abs() / mad
    out["anomaly_score"] = robust_z.mean(axis=1).round(3)
    out["risk_level"] = pd.cut(out["anomaly_score"], bins=[-np.inf, 1.5, 2.5, np.inf], labels=["Low", "Medium", "High"])
    return out.reset_index()

def recommended_capacity(anomaly_score: float, tier_invite_limit: int) -> int:
    """Conservative recommendation constrained by the declared tier ceiling."""
    multiplier = 1.0 if anomaly_score < 1.5 else 0.75 if anomaly_score < 2.5 else 0.5
    return max(1, int(tier_invite_limit * multiplier))
