from ..utils import validate_columns
from ..exceptions import (
    InvalidChartError,
    InvalidColumnError
)

FEATURE_CHARTS = {
    "comparison": ["bar", "boxplot"],
    "relationship": ["scatterplot", "heatmap"],
    "proportion": ["pie"],
    "distribution": ["histogram", "boxplot"]
}

CHART_REQUIREMENTS = {
    "bar": {
        "required": [],
        "any_of": ["categorical", "binary"],
        "optional": ["continuous"],
        "aggregation": "mean",
        "default_operation": "count"
    },

    "boxplot": {
        "required": ["continuous"],
        "optional": ["categorical", "binary"]
    },

    "pie": {
        "required": [],
        "any_of": ["categorical", "binary"]
    },

    "histogram": {
        "required": ["continuous"]
    },

    "scatterplot": {
        "required": ["continuous", "continuous"],
        "optional": ["categorical", "binary"]
    },

    "heatmap": {
        "required": ["continuous", "continuous"]
    }
}

class ChartSelector:
    '''
    For automated selection: It identifies suitable charts
    For manual selection: It verifies user's requested chart

    Every method returns a list of chart configurations, plain dicts such as
    ``{"kind": "bar", "x": "species", "y": "body_mass_g", "purpose": "comparison"}``.
    ``WorkflowEngine`` turns them into chart objects.

    Parameters
    ----------
    analyzer : DataAnalyzer
        Tells the selector what type each column is.
    max_charts : int, default 4
        Most charts suggested per purpose when columns are picked automatically.
    '''

    def __init__(self, column_types, max_charts=4):
        self.column_types = column_types
        self.max_charts = max_charts

    def __repr__(self):
        return f"ChartSelector(columns={len(self.column_types)}, max_charts={self.max_charts})"
    


    def get_applicable_charts(self, feature):
        return FEATURE_CHARTS[feature]

    def check(self):
        pass

    def get_compatible_charts(self, charts):
        column_types = list(self.column_types.values())

        counts = {
            "binary": column_types.count("binary"),
            "continuous": column_types.count("continuous"),
            "categorical": column_types.count("categorical")
        }

        compatible_charts = []

        

        for chart in charts:
            req=CHART_REQUIREMENTS[chart]

            ########## for "required" types ##########

            required = req.get("required", [])

            missing_req = False

            for datatype in required:
                available = counts.get(datatype, 0)
                needed = required.count(datatype) ## already handles required with 2 columns

                if available < needed:
                    missing_req = True
                    break

            if missing_req:
                continue


            ########## for "any_of" types ##########
            any_of = req.get("any_of", [])

            has_compatible_type = False

            for datatype in any_of:
                available_i = counts.get(datatype, 0)

                if available_i >= 1:
                    has_compatible_type = True
                    break

            if any_of and not has_compatible_type:
                continue



            compatible_charts.append(chart)

        return compatible_charts

        