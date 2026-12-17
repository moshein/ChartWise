
from .core.workflow import WorkflowEngine
from .utils import validate_dataframe


PURPOSES = (
    "comparison",
    "proportion",
    "relationship",
    "distribution"
)


class Explorer:
    '''
    User-friendly interface for exploring datasets through
    automatic data visualization.

    Parameters
    ----------
    data : pandas.DataFrame
        Dataset to visualize.
    show : bool, default True
        Display charts automatically.
    '''

    def __init__(self, data, show=True):
        validate_dataframe(data)

        self._engine = WorkflowEngine(data)
        self._show = show

    def __repr__(self):
        return (
            f"Explorer(rows={len(self.data)}, "
            f"columns={self.data.shape[1]})"
        )

    @property
    def data(self):
        return self._engine.data.copy()

    @property
    def column_types(self):
        return self._engine.column_types.copy()

    def _generate_charts(self, feature):
        return self._engine.run(feature)

    def _run(self, feature, show=None):
        manager = self._generate_charts(feature)

        should_show = self._show if show is None else show

        if should_show and len(manager):
            manager.display()

        return manager

    def compare(self, show=None):
        return self._run("comparison", show)

    def proportion(self, show=None):
        return self._run("proportion", show)

    def relationships(self, show=None):
        return self._run("relationship", show)

    def distribution(self, show=None):
        return self._run("distribution", show)

    def explore(self, include=None, show=None):
        if include is None:
            include = PURPOSES
        elif isinstance(include, str):
            include = [include]

        for purpose in include:
            if purpose not in PURPOSES:
                raise ValueError(f"Unknown purpose: {purpose}")

        results = {}

        for purpose in include:
            manager = self._run(purpose, show)

            if len(manager):
                results[purpose] = manager

        return results
