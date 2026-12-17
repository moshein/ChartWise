from ..exceptions import InvalidChartError

class ConfigurationGenerator:

    def __init__(self, column_types):
        self._column_types = column_types

    def get_columns_by_type(self):
        columns_by_type = {
            "continuous": [],
            "binary": [],
            "categorical": []
        }


        for column in self._column_types:
            if self._column_types[column] == "continuous":
                columns_by_type["continuous"].append(column)

            elif self._column_types[column] == "binary":
                columns_by_type["binary"].append(column)

            elif self._column_types[column] == "categorical":
                columns_by_type["categorical"].append(column)

        return columns_by_type

    def generate_configuration(self, chart):
        supported_charts = [
        "bar",
        "pie",
        "histogram",
        "boxplot",
        "scatterplot",
        "heatmap"
        ]

        if chart not in supported_charts:
            raise InvalidChartError(f"Unsupported chart type: {chart}")

        columns_by_type = self.get_columns_by_type()

        configurations = []

        if chart == "bar":
            ## for charts with x and y variables
            if columns_by_type["continuous"]:
                for x_column in columns_by_type["categorical"] + columns_by_type["binary"]:
                    for y_column in columns_by_type["continuous"]:
                        initial_config = {
                            "chart": chart,
                            "x": x_column,
                            "y": y_column,
                            "aggregation": "mean"
                        }

                        configurations.append(initial_config)

            ## for charts with only x variable
            else:
                for x_column in columns_by_type["categorical"] + columns_by_type["binary"]:
                    initial_config = {
                        "chart": chart,
                        "x": x_column,
                        "aggregation": "count"
                    } 

                    configurations.append(initial_config)

        elif chart == "pie":
            for x_column in columns_by_type["categorical"] + columns_by_type["binary"]:
                initial_config = {
                    "chart": chart,
                    "x": x_column,
                    "aggregation": "count"
                }

                configurations.append(initial_config)

        elif chart == "histogram":
            for x_column in columns_by_type["continuous"]:
                initial_config = {
                    "chart": chart,
                    "x": x_column
                }

                configurations.append(initial_config)

        elif chart == "boxplot":
            grouping_columns = (
                columns_by_type["categorical"] + columns_by_type["binary"]
            )

            if grouping_columns:
                for x_column in grouping_columns:
                    for y_column in columns_by_type["continuous"]:
                        initial_config = {
                            "chart": chart,
                            "x": x_column,
                            "y": y_column
                            }
                
                        configurations.append(initial_config)
            else:
                for y_column in columns_by_type["continuous"]:
                    initial_config = {
                        "chart": chart,
                        "y": y_column
                        }
                
                    configurations.append(initial_config)

        elif chart == "scatterplot":
            for i in range(len(columns_by_type["continuous"])):
                for j in range(i+1, len(columns_by_type["continuous"])):
                    initial_config = {
                        "chart": chart,
                        "x": columns_by_type["continuous"][i],
                        "y": columns_by_type["continuous"][j]
                    }

                    configurations.append(initial_config)

        elif chart =="heatmap":
            continuous_columns = columns_by_type["continuous"]

            if len(continuous_columns) >= 2:
                initial_config = {
                    "chart": chart,
                    "columns": continuous_columns,
                    "method": "pearson"
                }

                configurations.append(initial_config)

        
        return configurations


        