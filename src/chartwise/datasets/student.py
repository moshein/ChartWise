"""UCI Student Performance toy dataset."""

import pandas as pd

from ..exceptions import InvalidDataError
from ._resources import read_bundled_csv

_FILES = {
    "math": "student-mat.csv",
    "portuguese": "student-por.csv",
}

# Original column name -> readable snake_case name.
_COLUMN_NAMES = {
    "school": "school",
    "sex": "sex",
    "age": "age",
    "address": "address",
    "famsize": "family_size",
    "Pstatus": "parent_status",
    "Medu": "mother_education",
    "Fedu": "father_education",
    "Mjob": "mother_job",
    "Fjob": "father_job",
    "reason": "school_reason",
    "guardian": "guardian",
    "traveltime": "travel_time",
    "studytime": "study_time",
    "failures": "past_failures",
    "schoolsup": "school_support",
    "famsup": "family_support",
    "paid": "paid_classes",
    "activities": "activities",
    "nursery": "nursery",
    "higher": "wants_higher_education",
    "internet": "internet",
    "romantic": "romantic",
    "famrel": "family_relationship",
    "freetime": "free_time",
    "goout": "going_out",
    "Dalc": "workday_alcohol",
    "Walc": "weekend_alcohol",
    "health": "health",
    "absences": "absences",
    "G1": "grade_1",
    "G2": "grade_2",
    "G3": "final_grade",
}

# Short codes in the original file -> readable labels.
_LABELS = {
    "school": {"GP": "Gabriel Pereira", "MS": "Mousinho da Silveira"},
    "sex": {"F": "female", "M": "male"},
    "address": {"U": "urban", "R": "rural"},
    "family_size": {"LE3": "3 or fewer", "GT3": "more than 3"},
    "parent_status": {"T": "together", "A": "apart"},
}

_CATEGORY_ORDER = {
    "school": ["Gabriel Pereira", "Mousinho da Silveira"],
    "sex": ["female", "male"],
    "address": ["urban", "rural"],
    "family_size": ["3 or fewer", "more than 3"],
    "parent_status": ["together", "apart"],
    "mother_job": ["at_home", "health", "services", "teacher", "other"],
    "father_job": ["at_home", "health", "services", "teacher", "other"],
    "school_reason": ["course", "home", "reputation", "other"],
    "guardian": ["mother", "father", "other"],
}

_YES_NO_COLUMNS = [
    "school_support",
    "family_support",
    "paid_classes",
    "activities",
    "nursery",
    "wants_higher_education",
    "internet",
    "romantic",
]


def load_student(subject="math"):
    """
    Load the UCI Student Performance dataset.

    Grades, demographics and social and school-related information for
    secondary-school students at two Portuguese schools. It works well for
    histograms (final grade), scatter plots (``grade_1`` vs. ``final_grade``),
    bar and pie charts (school, guardian, mother's job), box plots (final
    grade by study time) and correlation heatmaps (the numeric columns).

    Parameters
    ----------
    subject : {"math", "portuguese"}, default "math"
        Which course to load: ``"math"`` has 395 students and
        ``"portuguese"`` has 649 students.

    Returns
    -------
    pandas.DataFrame
        One row per student with 33 columns. Original column names are
        renamed to readable snake_case and short codes are spelled out:

        * Text columns (``school``, ``sex``, ``address``, ``family_size``,
          ``parent_status``, ``mother_job``, ``father_job``,
          ``school_reason``, ``guardian``) are ``category``.
        * Yes/no columns (``school_support``, ``family_support``,
          ``paid_classes``, ``activities``, ``nursery``,
          ``wants_higher_education``, ``internet``, ``romantic``) are
          ``bool``.
        * Everything else is ``int64``:

          - ``age``: 15 to 22; ``absences``: 0 to 93.
          - ``grade_1``, ``grade_2``, ``final_grade``: grades from 0 to 20.
          - ``mother_education``, ``father_education``: 0 = none,
            1 = primary (4th grade), 2 = 5th to 9th grade, 3 = secondary,
            4 = higher education.
          - ``travel_time``: 1 = under 15 min, 2 = 15-30 min,
            3 = 30-60 min, 4 = over 1 hour.
          - ``study_time`` (weekly): 1 = under 2 h, 2 = 2-5 h,
            3 = 5-10 h, 4 = over 10 h.
          - ``past_failures``: number of past class failures (0 to 3,
            where 3 means 3 or more).
          - ``family_relationship``, ``free_time``, ``going_out``,
            ``workday_alcohol``, ``weekend_alcohol``, ``health``:
            1 = very low/bad to 5 = very high/good.

        The dataset has no missing values.

    Raises
    ------
    InvalidDataError
        If ``subject`` is not ``"math"`` or ``"portuguese"``.

    Notes
    -----
    Source: Cortez, P. (2008). *Student Performance* [Dataset].
    UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T.
    License: CC BY 4.0.

    Examples
    --------
    >>> from chartwise.datasets import load_student
    >>> students = load_student()
    >>> students.shape
    (395, 33)
    """
    if subject not in _FILES:
        raise InvalidDataError(
            f"subject must be one of {sorted(_FILES)}, got {subject!r}."
        )

    data = read_bundled_csv(_FILES[subject], sep=";")
    data = data.rename(columns=_COLUMN_NAMES)

    for column, mapping in _LABELS.items():
        data[column] = data[column].map(mapping)
    for column, categories in _CATEGORY_ORDER.items():
        data[column] = pd.Categorical(data[column], categories=categories)
    for column in _YES_NO_COLUMNS:
        data[column] = data[column].map({"yes": True, "no": False}).astype(bool)

    remaining = [
        column
        for column in data.columns
        if column not in _CATEGORY_ORDER and column not in _YES_NO_COLUMNS
    ]
    for column in remaining:
        data[column] = data[column].astype("int64")

    return data
