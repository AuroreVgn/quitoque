"""Regression tests for Quitoque recipe metadata parsing."""

from custom_components.quitoque.metadata import (
    _iso_duration_minutes,
    _normalise_name,
    _recipe_page_matches,
)


def test_iso_and_human_durations_are_converted_to_minutes():
    assert _iso_duration_minutes("PT1H25M") == 85
    assert _iso_duration_minutes("P1DT2H") == 1560
    assert _iso_duration_minutes("35 min") == 35
    assert _iso_duration_minutes("1 h 15") == 75
    assert _iso_duration_minutes(None) is None


def test_recipe_names_are_normalised_for_matching():
    assert _normalise_name("L’été de l'aubergine !") == "l été de l aubergine"


def test_recipe_page_requires_matching_recipe_title():
    matching = (
        '<script type="application/ld+json">'
        '{"@type":"Recipe","name":"Poulet rôti"}'
        "</script>"
    )
    unrelated = "<h1>Gratin de courgettes</h1>"
    assert _recipe_page_matches(matching, "Poulet rôti")
    assert not _recipe_page_matches(unrelated, "Poulet rôti")
