from .manager import ChartManager
from .analyzer import DataAnalyzer
from .selector import ChartSelector, FEATURE_CHARTS
from .configuration_gen import ConfigurationGenerator
from ..utils import validate_dataframe


class WorkflowEngine:
    '''
    Coordinates the core ChartWise workflow:

    1. Analyze: DataAnalyzer identifies column types.
    2. Select: ChartSelector finds compatible chart types.
    3. Configure: ConfigurationGenerator generates chart configurations.
    4. Build: ChartManager creates and manages chart objects.

    Parameters
    ----------
    data : pandas.DataFrame
        Dataset to visualize.
    '''

    def __init__(self, data):
        validate_dataframe(data)

        self.data = data.copy()

        self.analyzer = DataAnalyzer(self.data)
        self.column_types = self.analyzer.identify_types()

        self.selector = ChartSelector(self.column_types)
        self.config_generator = ConfigurationGenerator(self.column_types)

        self.manager = ChartManager(self.data)
        
    def __repr__(self):
        return f"WorkflowEngine(rows={len(self.data)}, columns={self.data.shape[1]})"


    def run(self, feature):
        if feature not in FEATURE_CHARTS:
            raise ValueError(f"Unknown feature: {feature}")

        self.manager = ChartManager(self.data)

        compatible_charts = self.selector.get_compatible_charts(
            FEATURE_CHARTS[feature]
        )

        configurations = []

        for chart in compatible_charts:
            chart_configs = self.config_generator.generate_configuration(chart)
            configurations.extend(chart_configs)

        for config in configurations:
            self.manager.add_chart_from_config(config)

        return self.manager