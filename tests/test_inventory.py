import pytest


@pytest.mark.smoke
def test_six_products_are_listed(inventory_page):
    assert len(inventory_page.product_names()) == 6


@pytest.mark.regression
def test_sort_name_a_to_z(inventory_page):
    inventory_page.sort_by("Name (A to Z)")
    names = inventory_page.product_names()
    assert names == sorted(names)


@pytest.mark.regression
def test_sort_name_z_to_a(inventory_page):
    inventory_page.sort_by("Name (Z to A)")
    names = inventory_page.product_names()
    assert names == sorted(names, reverse=True)


@pytest.mark.regression
def test_sort_price_low_to_high(inventory_page):
    inventory_page.sort_by("Price (low to high)")
    prices = inventory_page.product_prices()
    assert prices == sorted(prices)


@pytest.mark.regression
def test_sort_price_high_to_low(inventory_page):
    inventory_page.sort_by("Price (high to low)")
    prices = inventory_page.product_prices()
    assert prices == sorted(prices, reverse=True)
