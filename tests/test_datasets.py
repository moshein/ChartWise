import pandas as pd
import pytest

from chartwise.datasets import load_penguins, load_sales, load_student
from chartwise.exceptions import InvalidDataError


def test_penguins_shape_and_columns():
    data = load_penguins()
    assert data.shape == (344, 8)
    assert list(data.columns) == [
        "species", "island", "bill_length_mm", "bill_depth_mm",
        "flipper_length_mm", "body_mass_g", "sex", "year",
    ]


def test_penguins_dtypes():
    data = load_penguins()
    for column in ["species", "island", "sex"]:
        assert isinstance(data[column].dtype, pd.CategoricalDtype)
    for column in ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]:
        assert data[column].dtype == "float64"
    assert data["year"].dtype == "int64"
    assert set(data["species"].unique()) == {"Adelie", "Chinstrap", "Gentoo"}


def test_penguins_dropna():
    assert load_penguins().isna().any(axis=1).sum() == 11
    clean = load_penguins(dropna=True)
    assert len(clean) == 333
    assert not clean.isna().any().any()
    assert list(clean.index) == list(range(333))


def test_sales_shape_and_dtypes():
    data = load_sales()
    assert data.shape == (600, 12)
    assert pd.api.types.is_datetime64_any_dtype(data["order_date"])
    assert data["order_date"].dt.year.eq(2025).all()
    for column in ["region", "customer_segment", "category", "product", "payment_method"]:
        assert isinstance(data[column].dtype, pd.CategoricalDtype)
    assert data["quantity"].dtype == "int64"
    assert not data.isna().any().any()
    assert data["order_id"].is_unique


def test_sales_revenue_matches_formula():
    data = load_sales()
    expected = (data["unit_price"] * data["quantity"] * (1 - data["discount"])).round(2)
    assert (data["revenue"] - expected).abs().max() < 0.011


@pytest.mark.parametrize("subject, rows", [("math", 395), ("portuguese", 649)])
def test_student_shape(subject, rows):
    data = load_student(subject)
    assert data.shape == (rows, 33)
    assert not data.isna().any().any()


def test_student_formatting():
    data = load_student()
    assert "final_grade" in data.columns and "G3" not in data.columns
    assert set(data["sex"].unique()) == {"female", "male"}
    assert set(data["school"].unique()) == {"Gabriel Pereira", "Mousinho da Silveira"}
    assert data["internet"].dtype == bool
    assert isinstance(data["mother_job"].dtype, pd.CategoricalDtype)
    for column in ["age", "grade_1", "grade_2", "final_grade", "absences"]:
        assert data[column].dtype == "int64"
    assert data["final_grade"].between(0, 20).all()


def test_student_rejects_unknown_subject():
    with pytest.raises(InvalidDataError):
        load_student("science")


def test_loaders_return_fresh_copies():
    first = load_penguins()
    first.loc[0, "body_mass_g"] = -1
    assert load_penguins().loc[0, "body_mass_g"] != -1
