from src.i18n import APPLICATION_ERROR, RULES, TICKET_ERROR


def test_bilingual_content_is_available() -> None:
    assert "CronosMC Rules" in RULES["en"]
    assert "Regolamento CronosMC" in RULES["it"]
    assert APPLICATION_ERROR["en"]
    assert APPLICATION_ERROR["it"]
    assert TICKET_ERROR["en"]
    assert TICKET_ERROR["it"]
