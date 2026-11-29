## parent (application of inheritance)

from abc import ABC, abstractmethod

class BasePlot(ABC):
    def __init__(self, data, title="Untitled Chart"):
        self._title = title
        self._data = data
        self._x_label = ""
        self._y_label = ""
        self._caption = ""
        self._auto_clean = True
        
    def __repr__(self):
        return (
            f"{self.__class__.__name__} \ntitle= {self._title!r}, \nn= {len(self._data)}, \nauto_clean = {self._auto_clean}, \nx_label = {self._x_label}, \ny_label = {self._y_label}, \ncaption = {self._caption}"
        )

    def __len__(self):
        return len(self._data)

    def __lt__(self, other):
        pass 
 
    @abstractmethod
    def display(self):
        '''Displays the chart'''
        pass

    @abstractmethod
    def clean_data(self):
        '''Manually clean the data'''
        pass

    @abstractmethod
    def save(self):
        '''Saves the chart to an image'''
        pass