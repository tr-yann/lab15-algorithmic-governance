from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def test_lab_scope_excludes_ai_and_machine_learning():
    markdown = "\n".join(p.read_text(encoding="utf-8") for p in ROOT.rglob("*.md"))
    banned = re.compile(r"\bAI\b|\bIA\b|machine learning|apprentissage automatique|generative AI|intelligence artificielle", re.IGNORECASE)
    assert not banned.search(markdown)


def test_policy_and_risk_classification_cover_gdpr_article_22():
    policy = (ROOT / "05-governance/algorithmic-policy_en.md").read_text(encoding="utf-8")
    classification = (ROOT / "02-architecture/risk-classification_en.md").read_text(encoding="utf-8")
    assert "GDPR Article 22" in policy
    assert "solely automated decision" in classification.lower()
    assert "human intervention" in policy
